'use strict';
const $ = id => document.getElementById(id);
const labels = {unreviewed:'未核',verified:'已核',needs_review:'待复核',unreadable:'不可辨',not_applicable:'不适用'};
let records=[], reviews={}, personalDrafts={}, visible=[], selected=null, word=null, online=false, dirty=false;
let wordSummaries=[], indexPage={offset:0,limit:100,word_count:0}, bootstrap=null, loading=false, saving=false;
let browseSeq=0, wordSeq=0, browseAbort=null, wordAbort=null, searchTimer=null, detailFlight=null;
const detailCache=new Map();
const localDrafts = new Map();
const reloadBookmarkKey = 'ipa-ocr-proof-reload';
const collaborative = !!document.querySelector('meta[name="proof-collaboration"]');
let comparison = null;
let sharedVersion=null, syncingWord=false, draftGeneration=0;
let indexSharedVersion=null, syncingIndex=false;
let presenceTab=null, presenceSequence=0, presenceTimer=0, presenceLastState=null, presencePeers=[];
window.prepareProofReload = () => {
 if (saving || dirty || localDrafts.size) return false;
 try {
  if ($('page-filter')) sessionStorage.setItem(reloadBookmarkKey, JSON.stringify({
   filters:Object.fromEntries(queryParams()), word, recordId:selected?.record_id,
  }));
 } catch {}
 return true;
};
const esc = text => String(text ?? '').replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const asset = path => '../'+String(path||'').replaceAll('\\','/').replace(/^\/+/, '');
const dialectDisplay = r => String(r.dialect_name||'').replace(/^\s*0?\d{1,2}\s*[.．、:：]\s*/, '');
const isNote = r => r.dialect_association_status==='not_asserted_source_position_only';
const positionDisplay = r => isNote(r)?`来源第 ${r.source_row_number} 行（非调查点）`:`${r.dialect_id} ${dialectDisplay(r)}`;
const currentReview = r => reviews[r.record_id]?.base_fingerprint===r.base_fingerprint?reviews[r.record_id]:null;
const sourceConflict = r => !!reviews[r.record_id]&&!currentReview(r);
const defaultValue = r => r.postprocessed_value ?? r.base_value;
const valueOf = r => normalizeCurrentReading(localDrafts.get(r.record_id)?.value ?? personalDraft(r)?.value ?? currentReview(r)?.value ?? defaultValue(r) ?? '');
const personalDraft = r => personalDrafts[r.record_id];
const manualDoubt = r => String(valueOf(r)||'').includes('/?');
function isHuman(r){return /human|manual|人工/i.test(typeof r.base_provenance==='string'?r.base_provenance:JSON.stringify(r.base_provenance));}
function queryParams(){
 const regex=$('search-regex').checked;
 const search=$('search').value;
 return new URLSearchParams({q:regex?search:search.trim(),regex:regex?'1':'0',kind:$('source').value,filter:$('filter').value,page:$('page-filter').value,exclude_blank:$('exclude-blank').checked?'1':'0',
  dialect:$('dialect-filter')?.value||'',reviewer:$('reviewer-filter')?.value||''});
}
async function getJSON(url,signal){const response=await fetch(url,{signal});const data=await response.json();if(!response.ok)throw responseError(response,data);return data;}
function responseError(response,data){
 if(response.status===401&&collaborative)$('relogin').hidden=false;
 const error=Error(data.error||'请求未完成');error.status=response.status;return error;
}
function currentEvidenceReady(){
 if(!selected)return false;
 const kind=$('page-view').hidden?'crop':'page', image=$(kind);
 const path=kind==='crop'?selected.crop_path:selected.page_image;
 return Boolean(path&&!image.hidden&&image.complete&&image.naturalWidth&&image.getAttribute('src')===asset(path)
  &&(kind==='crop'||image.dataset.locatedRecord===selected.record_id));
}
function hasDraftChanges(){
 return Boolean(selected&&(dirty||localDrafts.has(selected.record_id)||personalDraft(selected)));
}
function editingState(){const disabled=!online||!selected||loading||saving||bootstrap?.writable===false;$('manual-doubt').disabled=disabled;$('chinese-loanword').disabled=disabled;updateCellNav();$('jump-pending').disabled=!online||!selected||loading||saving;$('save').disabled=disabled;$('discard-draft').hidden=!collaborative;$('discard-draft').disabled=disabled||!hasDraftChanges();$('confirm').disabled=disabled||!currentEvidenceReady();$('value').readOnly=$('note').readOnly=disabled;$('reviewer').disabled=collaborative||disabled;$('symbols').hidden=bootstrap?.writable===false;$('previous').disabled=loading||!indexPage.currentWordIndex;$('next').disabled=loading||indexPage.currentWordIndex==null||indexPage.currentWordIndex>=indexPage.word_count-1;if(presenceTab){renderCellPresence();schedulePresence();}}
function connectionMessage(){if(bootstrap)$('connection').textContent=`${bootstrap.user?'校对账号 '+bootstrap.user.name:bootstrap.writable===false?'本地历史只读 · 正式校对请连接远程服务':'本地测试保存已连接'} · ${bootstrap.records.toLocaleString()} 个来源格 · 按词目加载，来源与历史按需读取`;}
function presenceActivity(activity){return activity==='editing'?'正在编辑':'正在查看';}
function renderCellPresence(){
 const entries=loading||!selected?[]:presencePeers.flatMap(peer=>peer.cells.filter(cell=>cell.record_id===selected.record_id)
  .map(cell=>`${peer.name}（${peer.id}） ${presenceActivity(cell.activity)}`));
 const status=$('cell-presence');
 const text=entries.length?`同格协作：${entries.join('、')}`:'';
 if(status.textContent!==text)status.textContent=text;
 status.hidden=!text;
}
function renderPresence(snapshot){
 presencePeers=snapshot?.peers||[];
 $('presence-count').textContent=snapshot?`在线 ${snapshot.online_count} 人`:'协作状态暂不可用';
 const selfLocation=snapshot?.self_location;
 const lines=(selfLocation?[selfLocation,...presencePeers]:presencePeers).map(peer=>{
  const locations=[...new Set(peer.cells.map(cell=>{
   const position=cell.dialect_name||cell.dialect_id||(cell.source_row_number?`来源第 ${cell.source_row_number} 行`:'');
   const page=cell.printed_page==null?`PDF${cell.pdf_page}`:`正文${cell.printed_page} PDF${cell.pdf_page}`;
   return `${presenceActivity(cell.activity)} · ${[cell.headword,position,page].filter(Boolean).join(' · ')}`;
  }))];
  return `${peer.name}（${peer===selfLocation?'自己':peer.id}） · ${locations.join('；')||'未选择来源格'}`;
 });
 $('presence-peers').replaceChildren(...(lines.length?lines:[snapshot?'当前没有活跃账号。':'正在重试连接。']).map(text=>{
  const item=document.createElement('li');item.textContent=text;return item;
 }));
 renderCellPresence();
}
async function publishPresence(force=false,away=false){
 if(!presenceTab||document.hidden&&!away)return;
 const record_id=!away&&!loading?selected?.record_id??null:null;
 const activity=away?'away':record_id&&(dirty||saving||localDrafts.has(record_id))?'editing':'viewing';
 const state=JSON.stringify([record_id,activity]);
 if(!force&&state===presenceLastState)return;
 presenceLastState=state;
 const sequence=++presenceSequence;
 const body=JSON.stringify({tab_id:presenceTab,sequence,record_id,activity});
 try{
  const response=await fetch('../api/presence',{method:'POST',headers:{'Content-Type':'application/json'},body,
   keepalive:away,signal:away?undefined:AbortSignal.timeout(4500)});
  if(away||sequence!==presenceSequence)return;
  const snapshot=await response.json();
  if(sequence!==presenceSequence)return;
  if(!response.ok)throw responseError(response,snapshot);
  renderPresence(snapshot);
  window.checkProofVersion?.(snapshot.code_version);
  syncSharedWord(snapshot.shared_version);
  syncWordIndex(snapshot.shared_version);
 }catch{
  if(!away&&sequence===presenceSequence){presenceLastState=null;renderPresence(null);}
 }
}
function schedulePresence(){
 if(!presenceTab||presenceTimer)return;
 presenceTimer=setTimeout(()=>{presenceTimer=0;publishPresence();},100);
}
function startPresence(){
 if(presenceTab)return;
 presenceTab=crypto.randomUUID().replaceAll('-','');
 $('presence').hidden=false;
 publishPresence(true);
 setInterval(()=>publishPresence(true),5000);
 document.addEventListener('visibilitychange',()=>publishPresence(!document.hidden,document.hidden));
 window.addEventListener('pagehide',()=>publishPresence(false,true));
 window.addEventListener('pageshow',event=>{if(event.persisted)publishPresence(true);});
}
function versionFor(r){
 const published=reviews[r.record_id];
 const draft=personalDraft(r);
 return {
  _expectedRevision:draft ? draft.previous_shared_revision : published?.revision??null,
  _expectedDraftRevision:draft?.revision??null,
  _baseFingerprint:draft?.base_fingerprint??r.base_fingerprint,
  _corpusVersion:draft ? draft.corpus_version??null : r.corpus_version,
 };
}
function retainDraft(){
 if(selected&&dirty){
  const rid=selected.record_id, old=localDrafts.get(rid);
  const version=old?{_expectedRevision:old._expectedRevision,_expectedDraftRevision:old._expectedDraftRevision,_baseFingerprint:old._baseFingerprint,_corpusVersion:old._corpusVersion}:versionFor(selected);
  localDrafts.set(rid,{...form(),...version});dirty=false;
 }
}
function form(){return {chinese_loanword:$('chinese-loanword').checked,value:$('value').value,note:$('note').value,reviewer:$('reviewer').value,text_status:$('text_status').value,diacritic_status:$('diacritic_status').value,tone_status:$('tone_status').value};}
const statusFields={text_status:'文字状态',diacritic_status:'附标状态',tone_status:'调值状态'};
const editableFields={value:'读音',note:'疑点 / 修订理由',chinese_loanword:'汉借词',reviewer:'校对者',...statusFields};
let savedForm;
function editorFields(record, latest){
 const fields={
  value:normalizeCurrentReading(latest.value??defaultValue(record)??''),
  note:latest.note||'',
  chinese_loanword:latest.chinese_loanword===true,
  reviewer:bootstrap?.user?.name??(latest.reviewer&&latest.reviewer!=='未署名'?latest.reviewer:(sessionStorage.getItem('yi-reviewer')||'')),
 };
 for(const key of Object.keys(statusFields)){
  const status=latest[key]||'unreviewed';
  fields[key]=Object.hasOwn(labels,status)?status:'';
 }
 return fields;
}
function updateDraftState(){
 if(!selected||!savedForm)return;
 const current=form();
 const changed=Object.keys(editableFields).filter(key=>current[key]!==savedForm[key]);
 dirty=changed.length>0;
 if(!dirty)localDrafts.delete(selected.record_id);
 const show=value=>value?JSON.stringify(value):'（空）';
 const detail=changed.includes('value')?`（${show(savedForm.value)} → ${show(current.value)}）`:'';
 $('save-message').textContent=dirty
  ?`未保存：${changed.map(key=>editableFields[key]).join('、')}${detail}`
  :'当前输入与已保存内容一致。';
 editingState();updateCellBadge();schedulePresence();
}
const ipaInputMap={'\u02a3':'dz','\u02a4':'dʒ','\u02a5':'dʑ','\u02a6':'ts','\u02a7':'tʃ','\u02a8':'tɕ'};
const ipaInputNeedsGlobal=/[\u02a3-\u02a8]/g;
function normalizeCurrentReading(text){
 return text.replaceAll('\u0331','\u0320').replace(/ə\u0320˞|ə˞\u0320?/g,
  match=>match==='ə˞'?'ɚ':'ɚ\u0320').normalize('NFD');
}
function normalizeIpaInput(text,caret,{ipa=true}={}){
 const source=String(text??'');
 const normalize=value=>ipa?normalizeCurrentReading(value.replace(ipaInputNeedsGlobal,ch=>ipaInputMap[ch])):value.replaceAll('\u0331','\u0320').normalize('NFD');
 const out=normalize(source);
 if(!caret)return out;
 if(source===out)return [out,...caret];
 const moved=p=>Math.min(normalize(source.slice(0,p)).length,out.length);
 return [out,moved(caret[0]),moved(caret[1])];
}
function normalizeIpaField(field,options){
 const [value,start,end]=normalizeIpaInput(field.value,[field.selectionStart,field.selectionEnd],options);
 if(value===field.value)return;
 const direction=field.selectionDirection;
 field.value=value;
 field.setSelectionRange(start,end,direction);
}
function insertIpa(symbol){
 const t=$('value');if(t.readOnly)return;
 t.setRangeText(normalizeIpaInput(symbol),t.selectionStart,t.selectionEnd,'end');t.focus();t.dispatchEvent(new Event('input'));
}
function hideIpaTooltip(){const tip=$('ipa-tooltip');if(tip?.matches(':popover-open'))tip.hidePopover();}
function showIpaTooltip(button){
 let tip=$('ipa-tooltip');
 if(!tip){tip=document.createElement('div');tip.id='ipa-tooltip';tip.setAttribute('popover','manual');tip.setAttribute('role','tooltip');const glyph=document.createElement('div');glyph.className='ipa-tooltip-glyph';const description=document.createElement('div');description.className='ipa-tooltip-description';tip.append(glyph,description);document.body.append(tip);}
 tip.querySelector('.ipa-tooltip-glyph').textContent=button.textContent;
 tip.querySelector('.ipa-tooltip-description').textContent=button.dataset.ipaDescription;
 if(!tip.matches(':popover-open'))tip.showPopover();
 const rect=button.getBoundingClientRect(),box=tip.getBoundingClientRect();
 const x=Math.max(8,Math.min(rect.left+(rect.width-box.width)/2,innerWidth-box.width-8));
 let y=rect.top-box.height-10;if(y<8)y=rect.bottom+10;
 tip.style.left=x+'px';tip.style.top=Math.max(8,Math.min(y,innerHeight-box.height-8))+'px';
}
function ipaButton(item){
 const symbol=typeof item==='string'?item:item.value,b=document.createElement('button');b.type='button';b.className='ipa-symbol-button';
 b.textContent=/^\p{M}/u.test(symbol)?'◌'+symbol:symbol;
 b.dataset.ipaDescription=(item.label?item.label+' · ':'')+'插入 '+b.textContent+' · '+[...symbol].map(c=>'U+'+c.codePointAt(0).toString(16).toUpperCase().padStart(4,'0')).join(' ')+(item.names?' · '+item.names:'');
 b.setAttribute('aria-label','插入 '+b.textContent);b.setAttribute('aria-describedby','ipa-tooltip');
 b.onmouseenter=b.onfocus=()=>showIpaTooltip(b);b.onmouseleave=b.onblur=hideIpaTooltip;
 b.onmousedown=e=>e.preventDefault();b.onclick=()=>{hideIpaTooltip();insertIpa(symbol);};return b;
}
function setupIpaPalette(){
 const toolbar=$('symbols');
 const data=window.IPA_PALETTE, quick=new Map(['‘','¹','²','³','⁴','⁵','\u0329','\u0323','\u0325','\u0320','\u032a','\u0330','\u0303','\u0361','[?]','/?'].map(s=>[s,s]));
 for(const item of data?.groups.find(g=>g.id==='marks')?.items||[])quick.set(item.value,item);
 for(const [symbol,item] of quick){const b=ipaButton(item);if(symbol==='/?')b.dataset.ipaDescription='人工存疑 /?：审核过仍算人工确认，保留此标记';toolbar.append(b);}
 document.addEventListener('pointerdown',hideIpaTooltip,true);document.addEventListener('scroll',hideIpaTooltip,true);window.addEventListener('resize',hideIpaTooltip);
 document.addEventListener('keydown',e=>{if(e.key==='Escape')hideIpaTooltip();});
 if(!data)return;
 const toggle=document.createElement('button');toggle.type='button';toggle.id='ipa-toggle';toggle.textContent='声韵符号…';toggle.setAttribute('popovertarget','ipa-palette');toolbar.append(toggle);
 const panel=document.createElement('div');panel.id='ipa-palette';panel.setAttribute('popover','auto');panel.setAttribute('aria-label','声韵表IPA输入');
 const top=document.createElement('div');top.className='ipa-palette-head';
 const title=document.createElement('strong');title.textContent='声韵表 IPA';const close=document.createElement('button');close.type='button';close.textContent='关闭';close.onclick=()=>panel.hidePopover();top.append(title,close);
 const tabs=document.createElement('div');tabs.className='ipa-palette-tabs';tabs.setAttribute('role','group');tabs.setAttribute('aria-label','符号分类');
 const grid=document.createElement('div');grid.className='ipa-palette-grid';
 function show(group){grid.replaceChildren(...group.items.map(ipaButton));for(const b of tabs.children)b.setAttribute('aria-pressed',String(b.dataset.group===group.id));}
 for(const group of data.groups){const b=document.createElement('button');b.type='button';b.dataset.group=group.id;b.textContent=group.label;b.onclick=()=>show(group);tabs.append(b);}
 const hint=document.createElement('p');hint.textContent='点击插入光标处；附标接在基字后。悬停查看码位。';panel.append(top,tabs,grid,hint);document.body.append(panel);show(data.groups[0]);
}
function syncJumpPage(record){
 const input=$('jump-page');
 input.value=record?.printed_page??'';
 input.setCustomValidity('');
 $('jump-status').textContent='';
}
function setupPageJump(pages){
 const input=$('jump-page'), form=$('jump-form');
 const valid=new Set(pages.map(p=>Number(p.printed_page)).filter(n=>Number.isSafeInteger(n)&&n>0));
 const ranges=[];
 for(const page of [...valid].sort((a,b)=>a-b)){
  const last=ranges[ranges.length-1];
  if(last&&last[1]+1===page)last[1]=page;
  else ranges.push([page,page]);
 }
 const range=ranges.map(([a,b])=>a===b?String(a):a+'–'+b).join('、');
 $('jump-help').textContent='可定位的正文页码：'+range;
 input.disabled=form.querySelector('button').disabled=!valid.size;
 function validate(){
  const ok=/^[0-9]{1,6}$/.test(input.value)&&valid.has(Number(input.value));
  input.setCustomValidity(ok?'':'请输入有效的正文页码：'+range);
  return ok;
 }
 input.addEventListener('input',()=>{validate();$('jump-status').textContent='';});
 form.onsubmit=event=>{
  event.preventDefault();
  if(!validate()){input.reportValidity();return;}
  clearTimeout(searchTimer);
  renderWords({jumpPage:String(Number(input.value)),keepSelection:false});
 };
 $('jump-pending').onclick=()=>{
  if(!selected||loading||saving)return;
  clearTimeout(searchTimer);
  renderWords({afterConfirm:selected.record_id,offset:indexPage.offset,pendingJump:true});
 };
}
function renderWordIndex(data,params){
  indexPage=data;wordSummaries=data.words;indexSharedVersion=data.shared_version;const {confirmed,total}=data.progress;
  $('review-progress-text').textContent=`人工核对进度：已确认 ${confirmed.toLocaleString()} / ${total.toLocaleString()} 格（${total?(confirmed/total*100).toFixed(2):'0.00'}%）`;
  $('review-progress-bar').max=total||1;$('review-progress-bar').value=confirmed;$('review-progress-scope').textContent=$('exclude-blank').checked?'已排除空白格':'包含空白格';
  $('counts').textContent=`${data.word_count} 项 · ${data.cell_count} 格`;
  $('index-range').textContent=data.word_count?`${data.offset+1}–${data.offset+data.words.length} / ${data.word_count}`:'0 / 0';
  $('index-previous').disabled=!data.offset;$('index-next').disabled=data.offset+data.words.length>=data.word_count;
  const searching=['q','dialect','reviewer'].some(key=>params.get(key));
  $('words').innerHTML=wordSummaries.map(r=>{
   const progress=searching
    ? `<span title="已人工确认的匹配格 / 当前匹配格">${r.confirmed}/${r.cells}</span>`
    : `<span title="待人工确认的非空方言点 / 全部非空方言点">${r.remaining}/${r.nonempty}</span>`;
   return `<button class="${r.book_entry_id===word?'active':''}" data-word="${esc(r.book_entry_id)}"><span>${esc(r.headword_raw)}</span><small>${esc(r.book_entry_id)} ${progress}</small></button>`;
  }).join('');
  $('words').querySelectorAll('button').forEach(b=>b.onclick=()=>loadWord(b.dataset.word));
  const active=wordSummaries.findIndex(r=>r.book_entry_id===word);
  indexPage.currentWordIndex=active<0?null:indexPage.offset+active;
}

async function syncWordIndex(version){
 if(loading||saving||syncingIndex||!Number.isSafeInteger(version)||version<=(indexSharedVersion??-1))return;
 const seq=browseSeq, filters=queryParams().toString(), params=new URLSearchParams(filters);
 params.set('offset',indexPage.offset);params.set('limit',indexPage.limit);
 if(word)params.set('word',word);
 syncingIndex=true;
 try{
  const data=await getJSON('../api/words?'+params,AbortSignal.timeout(8000));
  if(seq!==browseSeq||loading||saving||params.get('word')!==(word||null)||filters!==queryParams().toString())return;
  renderWordIndex(data,params);
  editingState();
 }catch{ /* Retry on the next heartbeat. */ }
 finally{syncingIndex=false;}
}
function revealListItem(list,item,sticky){
 if(!item)return;
 if(!window.matchMedia('(max-width: 649px)').matches){
  item.scrollIntoView({block:'nearest'});
  return;
 }
 // On phones scroll only the list, never its parent page and editor.
 const bounds=list.getBoundingClientRect(), target=item.getBoundingClientRect();
 const top=bounds.top+(sticky?.getBoundingClientRect().height||0);
 if(target.top<top||target.height>bounds.bottom-top)list.scrollTop+=target.top-top;
 else if(target.bottom>bounds.bottom)list.scrollTop+=target.bottom-bounds.bottom;
}
function revealSelectedRow(){
 revealListItem($('dialect-list'),$('cells').querySelector('tr.selected'),document.querySelector('#dialect-list th'));
}
async function renderWords({locateFirstPending=false,afterConfirm=null,offset=0,keepSelection=true,navigate=null,lastCell=false,restore=null,jumpPage=null,pendingJump=false}={}){
 retainDraft();const seq=++browseSeq;browseAbort?.abort();wordAbort?.abort();++wordSeq;browseAbort=new AbortController();loading=true;editingState();
 clearEvidenceImages('正在读取词目…');
 $('search-error').textContent='';
 $('search').removeAttribute('aria-invalid');
 const params=queryParams();params.set('offset',offset);params.set('limit',100);
 if(jumpPage){params.set('jump_page',jumpPage);params.set('page','all');}
 else if(afterConfirm){params.set('locate','pending');params.set('after',afterConfirm);}else if(locateFirstPending)params.set('locate','pending');else if(restore?.word){params.set('word',restore.word);}else if(word&&(keepSelection||navigate)){params.set('word',word);if(navigate)params.set('navigate',navigate);}
 if(pendingJump)params.set('pending_from_page','1');
 if(collaborative)params.set('include_word','1');
 try{
  const data=await getJSON('../api/words?'+params,browseAbort.signal);if(seq!==browseSeq)return;
  if((jumpPage||pendingJump)&&!data.selection){
   syncJumpPage(selected);$('jump-status').textContent=pendingJump?'当前筛选下，本页及之后没有待核记录。':'当前筛选下第 '+jumpPage+' 页没有词目';loading=false;refreshEvidenceImages();editingState();return;
  }
  if(jumpPage)$('page-filter').value='all';
  $('jump-status').textContent='';
  renderWordIndex(data,params);
  const target=data.selection;
  if(target){
   const exactTarget=Boolean(afterConfirm||locateFirstPending);
   const rid=restore?.word===target.book_entry_id?restore.recordId:!exactTarget&&!navigate&&target.book_entry_id===word?selected?.record_id:target.record_id;
   const loaded=await loadWord(target.book_entry_id,rid,seq,params,exactTarget,lastCell,data.selected_word);
   if(!loaded||seq!==browseSeq)return;
  }
  else{records=visible=[];reviews={};personalDrafts={};selected=null;word=null;syncJumpPage(null);loading=false;renderCells();}
  if(jumpPage||locateFirstPending||afterConfirm||restore)requestAnimationFrame(()=>{
   if(seq!==browseSeq)return;
   revealListItem($('word-index'),$('words').querySelector('button.active'),document.querySelector('.index-tools'));
   revealSelectedRow();
  });
  return data;
 }catch(error){
  if(error.name==='AbortError'||seq!==browseSeq)return;
  loading=false;refreshEvidenceImages();editingState();
  if(params.get('regex')==='1'&&error.status===400&&error.message.startsWith('正则')){
   $('search').setAttribute('aria-invalid','true');
   $('search-error').textContent=error.message;
  }else $('save-message').textContent=`读取未完成：${error.message}`;
 }
}
async function loadWord(key,preferred=null,catalogToken=browseSeq,filters=queryParams(),exactTarget=false,lastCell=false,included=null){
 const draftAtStart=draftGeneration;
 retainDraft();const seq=++wordSeq;wordAbort?.abort();wordAbort=new AbortController();loading=true;editingState();
 clearEvidenceImages('正在读取词目…');
 const params=new URLSearchParams(filters);params.set('word',key);
 try{
  const data=included??await getJSON('../api/word?'+params,wordAbort.signal);if(seq!==wordSeq||catalogToken!==browseSeq)return;
  if(draftAtStart!==draftGeneration)return loadWord(key,preferred,catalogToken,filters,exactTarget,lastCell);
  const rows=data.records.map(record=>({...record,corpus_version:data.corpus_version}));
  const target=lastCell?rows.at(-1):rows.find(r=>r.record_id===preferred);
  if(exactTarget&&(!target||data.reviews[preferred]?.action==='confirm'&&data.reviews[preferred].base_fingerprint===target.base_fingerprint)){
   throw Error('待复核记录已变动，请重新定位');
  }
  sharedVersion=data.shared_version;
  retainDraft();records=visible=rows;reviews=data.reviews;personalDrafts=data.drafts||{};word=key;selected=target||records[0]||null;
  syncJumpPage(selected);
  indexPage.currentWordIndex=indexPage.offset+wordSummaries.findIndex(r=>r.book_entry_id===key);
  online=true;loading=false;connectionMessage();$('words').querySelectorAll('button').forEach(b=>b.classList.toggle('active',b.dataset.word===key));renderCells();
  return true;
 }catch(error){if(error.name!=='AbortError'&&seq===wordSeq){loading=false;refreshEvidenceImages();$('save-message').textContent=`词目读取未完成：${error.message}`;editingState();}}
}
async function syncSharedWord(version){
 if(!word||loading||saving||syncingWord||!Number.isSafeInteger(version)||version<=sharedVersion)return;
 const draftAtStart=draftGeneration, sequence=wordSeq, pinned=selected?.record_id, params=queryParams();
 params.set('word',word);
 if(pinned)params.set('pinned',pinned);
 syncingWord=true;
 try{
  const data=await getJSON('../api/word?'+params,AbortSignal.timeout(8000));
  if(draftAtStart!==draftGeneration||sequence!==wordSeq||loading||saving||pinned!==selected?.record_id)return;
  const rows=data.records.map(r=>({...r,corpus_version:data.corpus_version}));
  const preserve=pinned&&(dirty||localDrafts.has(pinned)||comparison);
  let next=rows.find(r=>r.record_id===pinned);
  if(preserve&&!next){
   next=selected;
   rows.splice(Math.min(records.indexOf(selected),rows.length),0,next);
   if(data.pinned_review)data.reviews[pinned]=data.pinned_review;
   if(data.pinned_draft)data.drafts[pinned]=data.pinned_draft;
  }
  const reviewChanged=id=>JSON.stringify(data.reviews[id])!==JSON.stringify(reviews[id]);
  const changed=rows.length!==records.length||rows.some((r,i)=>r.record_id!==records[i]?.record_id||
   reviewChanged(r.record_id)||
   data.drafts[r.record_id]?.revision!==personalDrafts[r.record_id]?.revision);
  sharedVersion=data.shared_version;
  detailCache.clear();detailFlight?.controller.abort();detailFlight=null;
  if(!changed)return;
  if(!rows.length){await renderWords({offset:indexPage.offset});return;}
  const selectedChanged=!next||reviewChanged(pinned)||
   data.drafts[pinned]?.revision!==personalDrafts[pinned]?.revision;
  if(preserve&&selectedChanged)retainDraft(); // Capture the version the user actually edited.
  reviews=data.reviews;personalDrafts=data.drafts;records=visible=rows;
  selected=next||rows[0];
  renderCellRows();
  if(selectedChanged){
   if(!preserve){updateSelection();return;}
   comparison=null;$('compare-panel').hidden=true;$('compare-latest').hidden=false;
   $('save-message').textContent='共享确认已更新。你的输入已保留，请比较最新版本后保存。';
   updateEvidence();
  }
 }catch{ /* Retry on the next heartbeat. */ }
 finally{syncingWord=false;}
}
function cellBadge(r){
 const rev=currentReview(r), confirmed=rev?.action==='confirm';
 let label;
 if(sourceConflict(r))label='来源已更新';
 else if(localDrafts.has(r.record_id)||(dirty&&selected?.record_id===r.record_id))label=confirmed?'人工确认 · 未保存草稿':'未保存草稿';
 else if(personalDraft(r))label=confirmed?'人工确认 · 我的草稿':'我的草稿';
 else if(confirmed)label=rev.manual_uncertainty?'人工确认·存疑':'人工确认';
 else if(manualDoubt(r))label='人工存疑';
 else if(rev)label='已有草稿';
 else if(r.ai_revision)label='AI修订 · 待人工确认';
 else if(r.issues?.length)label='有疑点';
 else label=isHuman(r)?'人工未审':'OCR 未审';
 return {label,className:confirmed?'badge good':'badge'};
}
const shortStatuses={
 '来源已更新':'源已更新','人工确认 · 未保存草稿':'确认·未存','未保存草稿':'未存稿',
 '人工确认 · 我的草稿':'确认·稿','人工确认·存疑':'确认·疑','AI修订 · 待人工确认':'AI待核','OCR 未审':'OCR待核'
};
function rowBadge({label,className}){
 const short=shortStatuses[label];
 const text=short?`<span class="full-status">${label}</span><span class="short-status" aria-hidden="true">${short}</span>`:label;
 return `<span class="${className}" title="${label}" aria-label="${label}">${text}</span>`;
}
function updateCellBadge(){
 const header=$('cell-status');
 header.hidden=!selected;
 if(!selected)return;
 const {label,className}=cellBadge(selected);
 const row=$('cells').querySelector('tr.selected .badge');
 header.textContent=label;header.className=className;
 if(row)row.outerHTML=rowBadge({label,className});
}
function renderCellRows(){
 const rows=visible.filter(r=>r.book_entry_id===word), first=rows[0];
 $('word-title').innerHTML=first?`${esc(first.headword_raw)}<small>${esc(word)} · PDF ${first.pdf_page} / 印刷页 ${first.printed_page}</small>`:'没有匹配的词目';
 $('cells').innerHTML=rows.map(r=>`<tr data-id="${esc(r.record_id)}" class="${selected?.record_id===r.record_id?'selected':''}"><td>${esc(positionDisplay(r))}</td><td title="${esc(valueOf(r))}">${esc(valueOf(r))||'<span style="font-size:12px;color:#999">空格</span>'}</td><td>${rowBadge(cellBadge(r))}</td></tr>`).join('');
 $('cells').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>select(rows.find(r=>r.record_id===tr.dataset.id)));
 updateCellBadge();
 return rows;
}
function renderCells(){
 const rows=renderCellRows();
 if(rows.length){if(!rows.some(r=>r.record_id===selected?.record_id))select(rows[0]);else updateSelection();}
 else{selected=null;scheduleInputCheck();$('cell-title').textContent='没有匹配的来源格';$('location').textContent='';$('value').value=$('note').value='';$('manual-doubt').checked=false;$('chinese-loanword').checked=false;$('sources').textContent=$('history').textContent=$('source-issues').textContent=$('issues').textContent='';clearEvidenceImages('没有匹配的来源格。');$('overlay').querySelector('polygon').setAttribute('points','');}
 editingState();
}
function updateCellNav(){
 const i=visible.indexOf(selected), busy=loading||saving||i<0;
 $('prev-cell').disabled=busy||(i===0&&!indexPage.currentWordIndex);
 $('next-cell').disabled=busy||(i===visible.length-1&&indexPage.currentWordIndex>=indexPage.word_count-1);
}
function moveCell(step){
 if($(step<0?'prev-cell':'next-cell').disabled)return;
 const target=visible[visible.indexOf(selected)+step];
 if(target)select(target);
 else renderWords({navigate:step<0?'previous':'next',lastCell:step<0});
}
function select(r){if(loading)return;retainDraft();selected=r;updateSelection();}
function evidenceIsOpen(){return $('sources').closest('details').open||$('history').closest('details').open;}
function updateEvidence(){
 if(!selected)return;const data=detailCache.get(selected.record_id);
 if(data){detailCache.delete(selected.record_id);detailCache.set(selected.record_id,data);renderEvidence(data.record,data.events);}
 else{$('sources').textContent='展开后加载来源候选。';$('history').textContent='展开后加载本格修订记录。';if(evidenceIsOpen())ensureEvidence();}
}
async function ensureEvidence(){
 if(!selected||!evidenceIsOpen())return;const rid=selected.record_id;
 if(detailCache.has(rid)){updateEvidence();return;}if(detailFlight?.rid===rid)return;
 detailFlight?.controller.abort();const flight={rid,controller:new AbortController()};detailFlight=flight;
 $('sources').textContent=$('history').textContent='正在加载本格详情…';
 try{const data=await getJSON('../api/cell?'+new URLSearchParams({record_id:rid}),flight.controller.signal);if(detailFlight!==flight)return;
  detailCache.set(rid,data);while(detailCache.size>60)detailCache.delete(detailCache.keys().next().value);
  if(selected?.record_id===rid)renderEvidence(data.record,data.events);
 }catch(error){if(error.name!=='AbortError'&&selected?.record_id===rid)$('sources').textContent=$('history').textContent=`详情读取未完成：${error.message}`;}
 finally{if(detailFlight===flight)detailFlight=null;}
}
function formatReviewTime(value){
 if(typeof value!=='string'||!/^\d{4}-\d{2}-\d{2}T.*(?:Z|[+-]\d{2}:?\d{2})$/i.test(value))return value??'';
 const time=Date.parse(value);
 if(!Number.isFinite(time))return value;
 return new Date(time+8*60*60*1000).toISOString().slice(0,19).replace('T',' ')+' UTC+8';
}
function renderEvidence(r,cellEvents=[]){
 $('sources').innerHTML=(r.sources||[]).map(s=>`<div class="source"><strong>${esc(s.method||s.source||'来源')}</strong><div class="ipa">${s.provenance==='not_run'?'（未运行）':esc(s.raw)||'（空）'}</div>${s.cell?`<small>${esc(s.cell)}</small>`:''}</div>`).join('')+(r.source_annotations?.length?`<div class="source"><strong>原书符号注记</strong><pre>${esc(JSON.stringify(r.source_annotations,null,2))}</pre></div>`:'')+(r.historical_review?`<div class="source"><strong>历史核查（不等于当前值已审定）</strong><pre>${esc(JSON.stringify(r.historical_review,null,2))}</pre></div>`:'');
 if(r.context_crop_path)$('sources').innerHTML+=`<div class="source"><a href="${esc(asset(r.context_crop_path))}" target="_blank" rel="noopener">查看完整上下文切片 ↗</a></div>`;
 if(r.postprocessing?.changes?.length){const rules=[...new Set(r.postprocessing.changes.map(c=>c.rule_id==='rhyme_gamma_to_rams_horn_v1'?'韵母位置 ɣ → ɤ':`${c.old} → ${c.new}`))].join('；');$('sources').innerHTML+=`<div class="source"><strong>后处理：${esc(rules)}（非人工审定）</strong><div class="ipa">${esc(r.base_value)} → ${esc(r.pre_ai_postprocessed_value??r.postprocessed_value)}</div><small>OCR与人工原值保留；已有网页修订优先。</small></div>`;}
 if(r.layout_status==='needs_review')$('sources').innerHTML+='<div class="source"><strong>扫描边界待核</strong><p>原书外框超出扫描范围；当前高亮只定位可见图像区域，不能据此确定原边界。</p></div>';
 if(r.historical_layout_revisions?.length)$('sources').innerHTML+=`<div class="source"><strong>定位修订（非读音修订）</strong><pre>${esc(JSON.stringify(r.historical_layout_revisions,null,2))}</pre></div>`;
 const savedHistory=cellEvents.slice().reverse().map(e=>`<div class="history-event"><strong>${esc(formatReviewTime(e.timestamp))} · ${esc(e.reviewer)} · ${e.action==='confirm'?'人工确认':'草稿'}</strong><div class="ipa">${esc(e.old_value)} → ${esc(e.value)}</div><div>${esc(e.note)}</div></div>`).join('');
 const sourceHistory=(r.historical_revisions||[]).slice().reverse().map(e=>`<div class="history-event"><strong>${esc(formatReviewTime(e.date))} · ${esc(e.reviewer)} · ${esc(e.layer)}</strong><div class="ipa">${esc(e.old_value)} → ${esc(e.new_value)}</div><div>${esc(e.reason)}</div></div>`).join('');
 $('history').innerHTML=savedHistory+sourceHistory||'尚无已落盘修订。';
}
let inputCheckTimer, inputCheckRequest;
function scheduleInputCheck(){
 clearTimeout(inputCheckTimer);
 inputCheckRequest?.abort();
 const panel=$('input-check'),record=selected,value=$('value').value;
 panel.hidden=true;panel.replaceChildren();
 if(!record||isNote(record)||!value.trim())return;
 const request=new AbortController();
 inputCheckRequest=request;
 inputCheckTimer=setTimeout(async()=>{
  try{
   const response=await fetch('../api/input-check',{method:'POST',headers:{'Content-Type':'application/json'},
    signal:request.signal,body:JSON.stringify({record_id:record.record_id,value})});
   if(!response.ok)throw new Error();
   const {issues}=await response.json();
   if(request.signal.aborted||selected!==record||$('value').value!==value)return;
   panel.innerHTML=issues.map(i=>`<div class="issue"><strong>${esc(i.code)}</strong> ${esc(i.message)}</div>`).join('');
   panel.hidden=!issues.length;
  }catch(error){
   if(!request.signal.aborted&&selected===record&&$('value').value===value){
    panel.textContent='当前输入提示暂时无法读取。';panel.hidden=false;
   }
  }
 },300);
}
function updateSelection(){
 if(!selected)return;const r=selected, rev=currentReview(r), draft=localDrafts.get(r.record_id), savedDraft=personalDraft(r), persisted=savedDraft||rev||r;
 savedForm=editorFields(r,persisted);
 const fields=draft?editorFields(r,draft):savedForm;
 dirty=false;
 comparison=null;$('compare-panel').hidden=true;
 document.querySelectorAll('#cells tr').forEach(tr=>tr.classList.toggle('selected',tr.dataset.id===r.record_id));
 updateCellBadge();
 $('cell-title').textContent=`${r.headword_raw} · ${positionDisplay(r)}`;
 document.querySelector('label[for="value"]').firstChild.nodeValue=isNote(r)?'当前说明 ':'当前读音 ';
 $('location').textContent=`${r.record_id} · PDF ${r.pdf_page} · 印刷页 ${r.printed_page} · 布局：${labels[r.layout_status]||r.layout_status||'未核'}`;
 let [w,h]=r.image_size||[1,1]; $('overlay').setAttribute('viewBox',`0 0 ${w} ${h}`);
 let p=r.polygon_image;if(!p&&r.bbox_image){const [x,y,xx,yy]=r.bbox_image;p=[[x,y],[xx,y],[xx,yy],[x,yy]];}
 $('overlay').querySelector('polygon').setAttribute('points',(p||[]).map(p=>p.join(',')).join(' '));
 refreshEvidenceImages();
 scheduleNextCrop();
 for(const [key,value] of Object.entries(fields)){
  if(key==='chinese_loanword')$('chinese-loanword').checked=value;
  else $(key).value=value;
 }
 $('manual-doubt').checked=fields.value.includes('/?');
 $('provenance').textContent=r.ai_revision&&!rev?'AI修订 · 仅核查目标音节，待人工确认':isNote(r)?'原书说明 · 仅按来源行定位':isHuman(r)?'人工最新录入 · 尚未人工审定':'视觉 OCR 候选 · 代理核对，待人工审定';
 $('source-issues').innerHTML=(r.issues||[]).map(i=>`<div class="issue"><strong>${esc(i.code)}</strong> ${esc(i.message||i.note||'')}</div>`).join('');
 $('issues').innerHTML=(r.postprocessing?.warnings||[]).map(i=>`<div class="issue"><strong>${esc(i.code)}</strong> ${esc(i.message)}</div>`).join('');
 if(manualDoubt(r))$('issues').innerHTML='<div class="issue">/?：人工存疑。审核过仍计为人工确认，疑问保留。</div>'+$('issues').innerHTML;
 if(isNote(r))$('issues').innerHTML='<div class="issue">本栏是原书说明。来源行仅用于定位，不代表该行调查点的读音。</div>'+$('issues').innerHTML;
 if(sourceConflict(r))$('issues').innerHTML+='<div class="issue">来源已更新：当前显示最新来源原值。旧修订不再作为当前值或已确认状态，已保留在修订历史；请重新核查并保存。</div>';
 scheduleInputCheck();
 updateEvidence();
 const base=draft||versionFor(r);
 const draftConflict=(draft||savedDraft)&&(base._expectedRevision!==(reviews[r.record_id]?.revision??null)||
   base._expectedDraftRevision!==(savedDraft?.revision??null)||base._baseFingerprint!==r.base_fingerprint||base._corpusVersion!==r.corpus_version);
 $('compare-latest').hidden=!collaborative||!draftConflict;
 $('save-message').textContent=draftConflict?'草稿基于较早的修订或来源，请比较最新版本。':draft?'有未保存草稿，关闭网页前请保存。':savedDraft?`个人草稿 · ${formatReviewTime(savedDraft.timestamp)}`:sourceConflict(r)?'需重新校对：已显示更新后的来源值，旧确认已失效。':rev?`已保存 · ${formatReviewTime(rev.timestamp)}`:'尚无修订。原有来源值完整保留。';
 editingState();
 if(!$('page-view').hidden){document.querySelector('.inspector').scrollTop=0;requestAnimationFrame(centerPageSelection);}
}
async function compareLatest(){
 const r=selected;
 if(!r)return;
 try{
  const params=new URLSearchParams({word:r.book_entry_id,exclude_blank:'0'});
  const latest=await getJSON('../api/word?'+params);
  if(selected!==r)return;
  const record=latest.records.find(item=>item.record_id===r.record_id);
  if(!record)throw Error('来源格已变更，请保存输入后重新定位。');
  const shared=latest.reviews[r.record_id];
  const mine=latest.drafts?.[r.record_id];
  comparison={record:{...record,corpus_version:latest.corpus_version},shared,mine};
  const validShared=shared?.base_fingerprint===record.base_fingerprint;
  $('compare-values').textContent=[
   '最新来源 · '+defaultValue(record),
   '共享确认 · '+(shared?`${shared.value}（${shared.reviewer}${validShared?'':'，来源已更新'}）`:'无'),
   '服务器上的个人草稿 · '+(mine?mine.value:'无'),
  ].join('\n');
  $('compare-panel').hidden=false;
 }catch(error){if(selected===r)$('save-message').textContent=error.message;}
}
function useLatest(){
 if(!comparison||comparison.record.record_id!==selected?.record_id||saving)return;
 const {record,shared,mine}=comparison;
 const rid=record.record_id;
  localDrafts.set(rid,{...form(),_baseFingerprint:record.base_fingerprint,_corpusVersion:record.corpus_version,
  _expectedRevision:shared?.revision??null,_expectedDraftRevision:mine?.revision??null});
 if(shared)reviews[rid]=shared;else delete reviews[rid];
 if(mine)personalDrafts[rid]=mine;else delete personalDrafts[rid];
 savedForm=editorFields(record,mine||currentReview(record)||record);
 records=visible=records.map(item=>item.record_id===rid?record:item);
 selected=record;detailCache.delete(rid);detailFlight?.controller.abort();detailFlight=null;
 renderCells();
 $('save-message').textContent='已保留输入并采用最新版本。核对当前原图后，再保存草稿或确认。';
}
async function save(action){
 if(!online||!selected||$('save').disabled||(action==='confirm'&&!currentEvidenceReady()))return;
 const r=selected, base=localDrafts.get(r.record_id)||versionFor(r);
 if(action==='discard_draft'){
  if(!hasDraftChanges())return;
  if(!window.confirm('放弃当前格的个人草稿及未保存输入？'))return;
 }
 const body={...form(),action,record_id:r.record_id,base_fingerprint:base._baseFingerprint,
  expected_revision:base._expectedRevision,expected_draft_revision:base._expectedDraftRevision,
  expected_corpus_version:base._corpusVersion,
  expected_author_id:bootstrap?.user?.id};
 saving=true;editingState();
 try{
  const response=await fetch('../api/reviews',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  const result=await response.json();
  if(!response.ok)throw responseError(response,result);
  $('relogin').hidden=true;
  if(action==='discard_draft'){
   draftGeneration++;
   localDrafts.delete(r.record_id);delete personalDrafts[r.record_id];detailCache.delete(r.record_id);
   if(detailFlight?.rid===r.record_id){detailFlight.controller.abort();detailFlight=null;}
   if(selected?.record_id===r.record_id){dirty=false;renderCells();}
   await renderWords({offset:indexPage.offset});
   $('save-message').textContent='已放弃个人草稿。';
   return;
  }
  if(collaborative&&action==='draft'){
   draftGeneration++;
   // Personal drafts do not change shared progress, default values or confirmation counts.
   localDrafts.delete(r.record_id);detailCache.delete(r.record_id);
   if(detailFlight?.rid===r.record_id){detailFlight.controller.abort();detailFlight=null;}
   if(word===r.book_entry_id&&!loading){
    personalDrafts[r.record_id]=result;
    if(selected?.record_id===r.record_id){dirty=false;renderCells();$('save-message').textContent='已保存个人草稿。';}
    else renderCellRows();
   }
   return;
  }
  reviews[r.record_id]=result;delete personalDrafts[r.record_id];
  detailCache.delete(r.record_id);detailFlight?.controller.abort();detailFlight=null;localDrafts.delete(r.record_id);dirty=false;
  if(!collaborative)sessionStorage.setItem('yi-reviewer',body.reviewer);
  const next=await renderWords(action==='confirm'?{afterConfirm:r.record_id,offset:indexPage.offset}:{});
  if(action==='confirm'){
   const status=result.unchanged?'上一格已确认，无需重复保存。':'已确认上一格。';
   const navigation=next?(next.selection?'已跳至下一条未人工确认记录。':'当前记录之后没有符合筛选条件的待确认格。'):'下一条读取未完成，请刷新或重试定位。';
   $('save-message').textContent=status+navigation+(result.manual_uncertainty?' /?存疑标记已保留。':'');
  }else $('save-message').textContent=collaborative?'已保存个人草稿。':'草稿已写入修订记录。';
 }catch(error){
  $('save-message').textContent=`保存未完成：${error.message}`;
  if(collaborative&&error.status===409){$('compare-latest').hidden=false;$('compare-panel').hidden=true;comparison=null;}
 }finally{saving=false;editingState();}
}
async function init(){
 // Keep section links on the current document even under the mounted <base>.
 for(const link of document.querySelectorAll('.mobile-jumps a')){
   link.href=location.pathname+location.search+link.hash;
 }
 loading=true;editingState();
 const fullPage=document.createElement('a');fullPage.id='full-page';fullPage.target='_blank';fullPage.rel='noopener';fullPage.textContent='打开全尺寸原图 ↗';$('page-caption').append(' ',fullPage);
 const positionHint=document.createElement('p');positionHint.id='page-position';positionHint.hidden=true;positionHint.textContent='已定位当前格，可上下滚动查看原页';$('page-view').before(positionHint);
 for(const k of ['text_status','diacritic_status','tone_status'])$(k).innerHTML=Object.entries(labels).map(([v,t])=>`<option value="${v}">${t}</option>`).join('');
 try{if(location.protocol==='file:')throw Error('请通过“启动校对”打开本机HTTP校对台。');bootstrap=await getJSON('../api/bootstrap');online=true;}
 catch(error){loading=false;$('connection').textContent=`无法连接校对服务：${error.message}`;$('connection').classList.add('offline');$('review-progress-text').textContent='请启动本地校对服务';document.querySelectorAll('.exports a').forEach(a=>a.removeAttribute('href'));$('value').readOnly=$('note').readOnly=true;editingState();return;}
 const exportsMenu=$('export-menu');
 document.addEventListener('click',event=>{
  if(!exportsMenu.contains(event.target)||event.target.closest('.export-links a'))exportsMenu.open=false;
 });
 exportsMenu.addEventListener('keydown',event=>{
  if(event.key==='Escape'){exportsMenu.open=false;exportsMenu.querySelector('summary').focus();}
 });
 if(collaborative){
  $('contributions').hidden=$('confirmed-export').hidden=$('draft-export').hidden=$('logout').hidden=false;
  $('filter').add(new Option('我的草稿','drafts'));
  $('logout').addEventListener('submit',event=>{
   if((saving||dirty||localDrafts.size)&&!window.confirm('有尚未保存的输入。退出登录？'))event.preventDefault();
  });
  $('compare-latest').onclick=compareLatest;$('use-latest').onclick=useLatest;
  const profile=document.createElement('a'), management=document.createElement('a');
  profile.href='../profile';profile.textContent='个人设置';
  management.href='../admin';management.hidden=true;
  $('logout').before(profile,management);
  async function refreshMembership(){
   if(document.hidden)return;
   try{
    const info=await getJSON('../api/membership');
    management.hidden=!info.admin;
    management.textContent=info.pending?'用户管理 · '+info.pending+' 条注册申请':'用户管理';
   }catch{management.hidden=true;}
  }
  refreshMembership();setInterval(refreshMembership,30000);
  document.addEventListener('visibilitychange',refreshMembership);
  startPresence();
 }
  const pageFilter=document.createElement('select');pageFilter.id='page-filter';pageFilter.setAttribute('aria-label','按原书页定位');
 pageFilter.innerHTML='<option value="all">全部页面</option>'+bootstrap.pages.map(p=>`<option value="${p.pdf_page}">正文 ${p.printed_page} 页 · PDF ${p.pdf_page}</option>`).join('');$('source').before(pageFilter);
 const scopeFilters=document.createElement('div');
 scopeFilters.className='index-scope-filters';
 for(const [id,title,placeholder,options] of [
  ['dialect-filter','方言点','全部方言点',bootstrap.dialects||[]],
  ['reviewer-filter','校对者','全部校对者',bootstrap.reviewers||[]],
 ]){
  const label=document.createElement('label');
  label.htmlFor=id;
  label.textContent=title;
  const select=document.createElement('select');
  select.id=id;
  select.add(new Option(placeholder,''));
  for(const {id:value,label:text} of options)select.add(new Option(text,value));
  scopeFilters.append(label,select);
 }
 $('filter').after(scopeFilters);
 $('source').querySelector('[value="ocr"]').textContent='OCR 词汇';$('source').insertAdjacentHTML('beforeend','<option value="notes">原书独立说明</option>');
 document.querySelector('thead th').textContent='调查点 / 来源行';
 connectionMessage();
 const search=$('search');
 const scheduleSearch=event=>{
  clearTimeout(searchTimer);
  if(event.isComposing)return;
  normalizeIpaField(search,{ipa:!$('search-regex').checked});
  searchTimer=setTimeout(()=>renderWords(),250);
 };
 search.addEventListener('input',scheduleSearch);
 search.addEventListener('compositionend',scheduleSearch);
 ['source','filter','page-filter','exclude-blank','search-regex','dialect-filter','reviewer-filter'].forEach(k=>$(k).addEventListener('change',()=>{clearTimeout(searchTimer);renderWords();}));
 setupPageJump(bootstrap.pages);
 $('index-previous').onclick=()=>renderWords({offset:Math.max(0,indexPage.offset-indexPage.limit),keepSelection:false});
 $('index-next').onclick=()=>renderWords({offset:indexPage.offset+indexPage.limit,keepSelection:false});
 for(const id of ['sources','history'])$(id).closest('details').addEventListener('toggle',()=>{if(evidenceIsOpen())ensureEvidence();else{detailFlight?.controller.abort();detailFlight=null;}});
 $('manual-doubt').addEventListener('change',()=>{
  const input=$('value');
  if($('manual-doubt').checked){
   if(!input.value.includes('/?'))input.value+='/?';
  }else{
   input.value=input.value.replaceAll('/?','');
  }
  input.dispatchEvent(new Event('input'));
 });
 Object.keys(editableFields).forEach(key=>$(key==='chinese_loanword'?'chinese-loanword':key).addEventListener('input',event=>{
  if(event.isComposing)return;
  if(key==='value'){
   const input=$('value');
   $('manual-doubt').checked=input.value.includes('/?');
   normalizeIpaField(input);
  }
  updateDraftState();
 }));
 $('value').addEventListener('compositionend',()=> $('value').dispatchEvent(new Event('input')));
 $('value').addEventListener('input',scheduleInputCheck);
 $('discard-draft').onclick=()=>save('discard_draft');$('save').onclick=()=>save('draft');$('confirm').onclick=()=>save('confirm');
 $('crop-tab').onclick=()=>showPage(false);$('page-tab').onclick=()=>showPage(true);
 $('prev-cell').onclick=()=>moveCell(-1);$('next-cell').onclick=()=>moveCell(1);
 $('previous').onclick=()=>moveWord(-1);$('next').onclick=()=>moveWord(1);
 setupIpaPalette();
 window.addEventListener('beforeunload',e=>{if(dirty||localDrafts.size){e.preventDefault();e.returnValue='';}});
 document.addEventListener('keydown',e=>{
  if(!e.shiftKey && e.key.toLowerCase()==='s'){
   const confirmShortcut=e.altKey && !e.ctrlKey && !e.metaKey;
   const draftShortcut=!e.altKey && (e.ctrlKey || e.metaKey);
   if(confirmShortcut || draftShortcut){
    e.preventDefault();
    e.stopPropagation();
    if(!e.repeat && !e.isComposing)save(confirmShortcut?'confirm':'draft');
    return;
   }
  }
  if(['INPUT','TEXTAREA','SELECT'].includes(document.activeElement.tagName))return;if(e.key==='ArrowDown'||e.key==='ArrowUp'){const rows=visible.filter(r=>r.book_entry_id===word),i=rows.findIndex(r=>r.record_id===selected?.record_id);const r=rows[i+(e.key==='ArrowDown'?1:-1)];if(r){e.preventDefault();select(r);revealSelectedRow();}}},true);
 let restore;
 try {
  restore=JSON.parse(sessionStorage.getItem(reloadBookmarkKey));
  sessionStorage.removeItem(reloadBookmarkKey);
 } catch {}
 if (restore?.filters) {
  const {q,kind,filter,page,exclude_blank,regex,dialect,reviewer}=restore.filters;
  $('search-regex').checked=regex==='1';
  search.value=normalizeIpaInput(q,null,{ipa:regex!=='1'});
  for (const [id,value] of [['source',kind],['filter',filter],['page-filter',page],['dialect-filter',dialect],['reviewer-filter',reviewer]]) {
   if (Array.from($(id).options).some(option=>option.value===value)) $(id).value=value;
  }
  $('exclude-blank').checked=exclude_blank==='1';
 }
 const initial=await renderWords({locateFirstPending:!restore?.word&&!$('reviewer-filter').value,restore});
 if(initial&&!initial.selection)$('save-message').textContent='当前筛选下没有未人工确认记录。';
}
function centerPageSelection(){
 if(loading||!selected||$('page-view').hidden||$('page').hidden)return;
 const r=selected,view=$('page-view'),stage=view.querySelector('.page-stage'),width=r.image_size?.[0];
 if(!width||!stage.clientWidth)return;
 let polygon=r.polygon_image;
 if(!polygon&&r.bbox_image){const [x,y,xx,yy]=r.bbox_image;polygon=[[x,y],[xx,yy]];}
 if(!polygon||polygon.length<2||!polygon.every(p=>p.length===2&&p.every(Number.isFinite)))return;
 const cy=polygon.reduce((sum,p)=>sum+p[1],0)/polygon.length;
 const scale=stage.clientWidth/width;
 // The page polygon remains in original pixels; only viewport scroll changes.
 const stageTop=stage.getBoundingClientRect().top-view.getBoundingClientRect().top+view.scrollTop;
 view.scrollTop=Math.max(0,stageTop+cy*scale-view.clientHeight/2);
 $('page').dataset.locatedRecord=r.record_id;
 editingState();
 $('page-tab').title='已定位当前格，可上下滚动查看原页';
 $('page-position').textContent='已定位当前格，可上下滚动查看原页';
}
function showImageState(image, message, ready=false){
 image.hidden=!ready;
 $(`${image.id}-status`).textContent=message;
 if(image.id==='page'){
  image.closest('.page-stage').hidden=!ready;
  $('page-caption').hidden=!ready;
  $('page-position').hidden=!ready||$('page-view').hidden;
  if(!ready)$('page-tab').removeAttribute('title');
 }
}
let nextCrop=null, cropTimer=null, cropFlight=null;
function scheduleNextCrop(){
 if(!collaborative||typeof Image==='undefined')return;
 clearTimeout(cropTimer);cropFlight?.abort();cropFlight=null;
 const origin=selected, generation=wordSeq, version=sharedVersion;
 cropTimer=setTimeout(async()=>{
  if(!origin||selected!==origin||generation!==wordSeq||version!==sharedVersion||loading)return;
  let candidate=visible.slice(visible.indexOf(origin)+1).find(r=>currentReview(r)?.action!=='confirm');
  if(!candidate){
   const i=wordSummaries.findIndex(w=>w.book_entry_id===word);
   if(i<0)return;
   const next=wordSummaries.slice(i+1).find(w=>w.first_pending_record_id);
   if(!next)return;
   const params=queryParams();params.set('word',next.book_entry_id);
   const controller=cropFlight=new AbortController();
   try{
    const data=await getJSON('../api/word?'+params,controller.signal);
    if(controller.signal.aborted||selected!==origin||generation!==wordSeq||
       version!==sharedVersion||data.shared_version!==version||data.corpus_version!==origin.corpus_version)return;
    candidate=data.records.find(r=>r.record_id===next.first_pending_record_id);
   }catch{return;}
  }
  if(!candidate?.crop_path)return;
  // Only reuse the immutable crop. Reviews and private drafts always come from navigation.
  const image=new Image();image.fetchPriority='low';
  nextCrop={id:candidate.record_id,version:origin.corpus_version,src:asset(candidate.crop_path),image};
  image.src=nextCrop.src;
 },180);
}
function setEvidenceImage(kind, path, emptyMessage){
 const previous=$(kind), src=path?asset(path):null;
 const label=kind==='crop'?'切片':'原页图';
 if(previous.getAttribute('src')===src){
  if(!src)showImageState(previous,emptyMessage??`当前格没有${label}。`);
  if(!src||previous.dataset.failed!=='true')return;
 }
 // Each request owns its element; a late event from an older element cannot show that image.
 const warm=kind==='crop'&&src&&nextCrop?.src===src&&nextCrop.id===selected?.record_id&&
  nextCrop.version===selected.corpus_version&&nextCrop.image.complete&&nextCrop.image.naturalWidth;
 const image=warm?nextCrop.image:document.createElement('img');
 if(warm)nextCrop=null;
 image.id=kind;image.alt=previous.alt;image.hidden=true;
 previous.replaceWith(image);
 showImageState(image,src?`正在加载${label}…`:emptyMessage??`当前格没有${label}。`);
 if(!src)return;
 if(warm){showImageState(image,'',true);editingState();return;}
 image.addEventListener('load',()=>{
  if($(kind)!==image)return;
  showImageState(image,'',true);
  if(kind==='page')centerPageSelection();
  editingState();
 },{once:true});
 image.addEventListener('error',()=>{
  if($(kind)!==image)return;
  image.dataset.failed='true';
  showImageState(image,`${label}加载失败，可重新选择当前格或切换证据视图。草稿仍可保存。`);
  editingState();
 },{once:true});
 image.src=src;
}
function clearEvidenceImages(message){
 setEvidenceImage('crop',null,message);
 setEvidenceImage('page',null,message);
 $('full-page').removeAttribute('href');
}
function refreshEvidenceImages(){
 setEvidenceImage('crop',selected?.crop_path);
 const path=selected?.page_image;
 if(path)$('full-page').href=asset(path);else $('full-page').removeAttribute('href');
 if(!$('page-view').hidden)setEvidenceImage('page',path);
 else if($('page').getAttribute('src')!==(path?asset(path):null))setEvidenceImage('page',null);
}
function showPage(show){
 $('page-view').hidden=!show;$('crop-view').hidden=show;$('page-tab').classList.toggle('active',show);$('crop-tab').classList.toggle('active',!show);
 if(show&&!loading){
  setEvidenceImage('page',selected?.page_image);
  document.querySelector('.inspector').scrollTop=0;
  requestAnimationFrame(centerPageSelection);
 }
 $('page-position').hidden=!show||$('page').hidden;
 editingState();
}
function moveWord(delta){if(!word||loading)return;const i=wordSummaries.findIndex(r=>r.book_entry_id===word),next=wordSummaries[i+delta];if(next)loadWord(next.book_entry_id);else renderWords({navigate:delta>0?'next':'previous'});}
init();
