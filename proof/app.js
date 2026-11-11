'use strict';
const $ = id => document.getElementById(id);
const labels = {unreviewed:'未核',verified:'已核',needs_review:'待复核',unreadable:'不可辨',not_applicable:'不适用'};
let records=[], reviews={}, visible=[], selected=null, word=null, online=false, dirty=false;
let wordSummaries=[], indexPage={offset:0,limit:100,word_count:0}, bootstrap=null, loading=false, saving=false;
let browseSeq=0, wordSeq=0, browseAbort=null, wordAbort=null, searchTimer=null, detailFlight=null;
const detailCache=new Map();
const localDrafts = new Map();
const esc = text => String(text ?? '').replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const asset = path => '../'+String(path||'').replaceAll('\\','/').replace(/^\/+/, '');
const dialectDisplay = r => String(r.dialect_name||'').replace(/^\s*0?\d{1,2}\s*[.．、:：]\s*/, '');
const isNote = r => r.dialect_association_status==='not_asserted_source_position_only';
const positionDisplay = r => isNote(r)?`来源第 ${r.source_row_number} 行（非调查点）`:`${r.dialect_id} ${dialectDisplay(r)}`;
const currentReview = r => reviews[r.record_id]?.base_fingerprint===r.base_fingerprint?reviews[r.record_id]:null;
const sourceConflict = r => !!reviews[r.record_id]&&!currentReview(r);
const defaultValue = r => r.postprocessed_value ?? r.base_value;
const valueOf = r => localDrafts.get(r.record_id)?.value ?? currentReview(r)?.value ?? defaultValue(r);
const manualDoubt = r => String(valueOf(r)||'').includes('/?');
function isHuman(r){return /human|manual|人工/i.test(typeof r.base_provenance==='string'?r.base_provenance:JSON.stringify(r.base_provenance));}
function queryParams(){return new URLSearchParams({q:$('search').value.trim(),kind:$('source').value,filter:$('filter').value,page:$('page-filter').value,exclude_blank:$('exclude-blank').checked?'1':'0'});}
async function getJSON(url,signal){const response=await fetch(url,{signal});const data=await response.json();if(!response.ok)throw Error(data.error||'读取失败');return data;}
function editingState(){const disabled=!online||!selected||loading||saving;$('save').disabled=$('confirm').disabled=disabled;$('value').readOnly=$('note').readOnly=!online||!selected||saving;$('reviewer').disabled=!online||!selected||saving;$('previous').disabled=loading||!indexPage.currentWordIndex;$('next').disabled=loading||indexPage.currentWordIndex==null||indexPage.currentWordIndex>=indexPage.word_count-1;}
function connectionMessage(){if(bootstrap)$('connection').textContent=`本地保存已连接 · ${bootstrap.records.toLocaleString()} 个来源格 · 按词目加载，来源与历史按需读取`;}
function retainDraft(){if(selected&&dirty){const old=localDrafts.get(selected.record_id);localDrafts.set(selected.record_id,{...form(),_expectedRevision:old?old._expectedRevision:(reviews[selected.record_id]?.revision||null),_baseFingerprint:old?old._baseFingerprint:selected.base_fingerprint});dirty=false;}}
function form(){return {value:$('value').value,note:$('note').value,reviewer:$('reviewer').value,text_status:$('text_status').value,diacritic_status:$('diacritic_status').value,tone_status:$('tone_status').value};}
function insertIpa(symbol){
 if(!online||!selected)return;
 const t=$('value');t.setRangeText(symbol.replaceAll('\u0331','\u0320'),t.selectionStart,t.selectionEnd,'end');t.focus();t.dispatchEvent(new Event('input'));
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
 const data=window.IPA_PALETTE, quick=new Map(['‘','¹','²','³','⁴','⁵','\u0329','\u0323','\u0325','\u0320','\u032a','\u0330','\u0303','[?]','/?'].map(s=>[s,s]));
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
async function renderWords({locateFirstPending=false,offset=0,keepSelection=true,navigate=null}={}){
 retainDraft();const seq=++browseSeq;browseAbort?.abort();wordAbort?.abort();++wordSeq;browseAbort=new AbortController();loading=true;editingState();
 const params=queryParams();params.set('offset',offset);params.set('limit',100);
 if(locateFirstPending)params.set('locate','pending');else if(word&&(keepSelection||navigate)){params.set('word',word);if(navigate)params.set('navigate',navigate);}
 try{
  const data=await getJSON('/api/words?'+params,browseAbort.signal);if(seq!==browseSeq)return;
  indexPage=data;wordSummaries=data.words;const {confirmed,total}=data.progress;
  $('review-progress-text').textContent=`人工核对进度：已确认 ${confirmed.toLocaleString()} / ${total.toLocaleString()} 格（${total?(confirmed/total*100).toFixed(2):'0.00'}%）`;
  $('review-progress-bar').max=total||1;$('review-progress-bar').value=confirmed;$('review-progress-scope').textContent=$('exclude-blank').checked?'已排除空白格':'包含空白格';
  $('counts').textContent=`${data.word_count} 项 · ${data.cell_count} 格`;
  $('index-range').textContent=data.word_count?`${data.offset+1}–${data.offset+data.words.length} / ${data.word_count}`:'0 / 0';
  $('index-previous').disabled=!data.offset;$('index-next').disabled=data.offset+data.words.length>=data.word_count;
  $('words').innerHTML=wordSummaries.map(r=>`<button data-word="${esc(r.book_entry_id)}"><span>${esc(r.headword_raw)}</span><small>${esc(r.book_entry_id)}</small></button>`).join('');
  $('words').querySelectorAll('button').forEach(b=>b.onclick=()=>loadWord(b.dataset.word));
  const target=data.selection;
  if(target){const rid=!locateFirstPending&&!navigate&&target.book_entry_id===word?selected?.record_id:target.record_id;await loadWord(target.book_entry_id,rid,seq);}
  else{records=visible=[];reviews={};selected=null;word=null;loading=false;renderCells();}
  if(seq===browseSeq&&locateFirstPending)requestAnimationFrame(()=>{$('words').querySelector('button.active')?.scrollIntoView({block:'nearest'});document.querySelector('#cells tr.selected')?.scrollIntoView({block:'nearest'});});
 }catch(error){if(error.name!=='AbortError'&&seq===browseSeq){loading=false;$('save-message').textContent=`读取未完成：${error.message}`;editingState();}}
}
async function loadWord(key,preferred=null,catalogToken=browseSeq){
 retainDraft();const seq=++wordSeq;wordAbort?.abort();wordAbort=new AbortController();loading=true;editingState();
 const params=queryParams();params.set('word',key);
 try{
  const data=await getJSON('/api/word?'+params,wordAbort.signal);if(seq!==wordSeq||catalogToken!==browseSeq)return;
  retainDraft();records=visible=data.records;reviews=data.reviews;word=key;selected=records.find(r=>r.record_id===preferred)||records[0]||null;
  indexPage.currentWordIndex=indexPage.offset+wordSummaries.findIndex(r=>r.book_entry_id===key);
  online=true;loading=false;connectionMessage();$('words').querySelectorAll('button').forEach(b=>b.classList.toggle('active',b.dataset.word===key));renderCells();
 }catch(error){if(error.name!=='AbortError'&&seq===wordSeq){loading=false;$('save-message').textContent=`词目读取未完成：${error.message}`;editingState();}}
}
function renderCells(){
 const rows=visible.filter(r=>r.book_entry_id===word), first=rows[0];
 $('word-title').innerHTML=first?`${esc(first.headword_raw)}<small>${esc(word)} · PDF ${first.pdf_page} / 印刷页 ${first.printed_page}</small>`:'没有匹配的词目';
 $('cells').innerHTML=rows.map(r=>{const rev=currentReview(r),state=sourceConflict(r)?'来源已更新':rev?.action==='confirm'?(manualDoubt(r)?'人工确认·存疑':'人工确认'):localDrafts.has(r.record_id)?'未保存草稿':manualDoubt(r)?'人工存疑':rev?'已有草稿':(r.issues||[]).length?'有疑点':isHuman(r)?'人工未审':'OCR 未审';return `<tr data-id="${esc(r.record_id)}" class="${selected?.record_id===r.record_id?'selected':''}"><td>${esc(positionDisplay(r))}</td><td title="${esc(valueOf(r))}">${esc(valueOf(r))||'<span style="font-size:12px;color:#999">空格</span>'}</td><td><span class="badge ${rev?.action==='confirm'?'good':''}">${state}</span></td></tr>`;}).join('');
 $('cells').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>select(rows.find(r=>r.record_id===tr.dataset.id)));
 if(rows.length){if(!rows.some(r=>r.record_id===selected?.record_id))select(rows[0]);else updateSelection();}
 else{selected=null;$('cell-title').textContent='没有匹配的来源格';$('value').value=$('note').value='';$('sources').textContent=$('history').textContent=$('issues').textContent='';$('crop').removeAttribute('src');$('overlay').querySelector('polygon').setAttribute('points','');}
 editingState();
}
function select(r){retainDraft();selected=r;updateSelection();}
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
 try{const data=await getJSON('/api/cell?'+new URLSearchParams({record_id:rid}),flight.controller.signal);if(detailFlight!==flight)return;
  detailCache.set(rid,data);while(detailCache.size>60)detailCache.delete(detailCache.keys().next().value);
  if(selected?.record_id===rid)renderEvidence(data.record,data.events);
 }catch(error){if(error.name!=='AbortError'&&selected?.record_id===rid)$('sources').textContent=$('history').textContent=`详情读取未完成：${error.message}`;}
 finally{if(detailFlight===flight)detailFlight=null;}
}
function renderEvidence(r,cellEvents=[]){
 $('sources').innerHTML=(r.sources||[]).map(s=>`<div class="source"><strong>${esc(s.method||s.source||'来源')}</strong><div class="ipa">${s.provenance==='not_run'?'（未运行）':esc(s.raw)||'（空）'}</div>${s.cell?`<small>${esc(s.cell)}</small>`:''}</div>`).join('')+(r.source_annotations?.length?`<div class="source"><strong>原书符号注记</strong><pre>${esc(JSON.stringify(r.source_annotations,null,2))}</pre></div>`:'')+(r.historical_review?`<div class="source"><strong>历史核查（不等于当前值已审定）</strong><pre>${esc(JSON.stringify(r.historical_review,null,2))}</pre></div>`:'');
 if(r.context_crop_path)$('sources').innerHTML+=`<div class="source"><a href="${esc(asset(r.context_crop_path))}" target="_blank" rel="noopener">查看完整上下文切片 ↗</a></div>`;
 if(r.postprocessing?.changes?.length){const rules=[...new Set(r.postprocessing.changes.map(c=>c.rule_id==='rhyme_gamma_to_rams_horn_v1'?'韵母位置 ɣ → ɤ':`${c.old} → ${c.new}`))].join('；');$('sources').innerHTML+=`<div class="source"><strong>后处理：${esc(rules)}（非人工审定）</strong><div class="ipa">${esc(r.base_value)} → ${esc(r.postprocessed_value)}</div><small>OCR与人工原值保留；已有网页修订优先。</small></div>`;}
 if(r.layout_status==='needs_review')$('sources').innerHTML+='<div class="source"><strong>扫描边界待核</strong><p>原书外框超出扫描范围；当前高亮只定位可见图像区域，不能据此确定原边界。</p></div>';
 if(r.historical_layout_revisions?.length)$('sources').innerHTML+=`<div class="source"><strong>定位修订（非读音修订）</strong><pre>${esc(JSON.stringify(r.historical_layout_revisions,null,2))}</pre></div>`;
 const savedHistory=cellEvents.slice().reverse().map(e=>`<div class="history-event"><strong>${esc(e.timestamp)} · ${esc(e.reviewer)} · ${e.action==='confirm'?'人工确认':'草稿'}</strong><div class="ipa">${esc(e.old_value)} → ${esc(e.value)}</div><div>${esc(e.note)}</div></div>`).join('');
 const sourceHistory=(r.historical_revisions||[]).slice().reverse().map(e=>`<div class="history-event"><strong>${esc(e.date)} · ${esc(e.reviewer)} · ${esc(e.layer)}</strong><div class="ipa">${esc(e.old_value)} → ${esc(e.new_value)}</div><div>${esc(e.reason)}</div></div>`).join('');
 $('history').innerHTML=savedHistory+sourceHistory||'尚无已落盘修订。';
}
function updateSelection(){
 if(!selected)return;const r=selected, rev=currentReview(r), draft=localDrafts.get(r.record_id), latest=draft||rev||r;
 document.querySelectorAll('#cells tr').forEach(tr=>tr.classList.toggle('selected',tr.dataset.id===r.record_id));
 $('cell-title').textContent=`${r.headword_raw} · ${positionDisplay(r)}`;
 document.querySelector('label[for="value"]').firstChild.nodeValue=isNote(r)?'当前说明 ':'当前读音 ';
 $('location').textContent=`${r.record_id} · PDF ${r.pdf_page} · 印刷页 ${r.printed_page} · 布局：${labels[r.layout_status]||r.layout_status||'未核'}`;
 $('crop').src=asset(r.crop_path);if(!$('page-view').hidden)setPageImage();
 $('full-page').href=asset(r.page_image);
 let [w,h]=r.image_size||[1,1]; $('overlay').setAttribute('viewBox',`0 0 ${w} ${h}`);
 let p=r.polygon_image;if(!p&&r.bbox_image){const [x,y,xx,yy]=r.bbox_image;p=[[x,y],[xx,y],[xx,yy],[x,yy]];}
 $('overlay').querySelector('polygon').setAttribute('points',(p||[]).map(p=>p.join(',')).join(' '));
 $('value').value=latest.value??defaultValue(r)??'';$('note').value=latest.note||'';$('reviewer').value=latest.reviewer&&latest.reviewer!=='未署名'?latest.reviewer:(sessionStorage.getItem('yi-reviewer')||'');
 ['text_status','diacritic_status','tone_status'].forEach(k=>$(k).value=latest[k]||'unreviewed');
 $('provenance').textContent=isNote(r)?'原书说明 · 仅按来源行定位':isHuman(r)?'人工最新录入 · 尚未人工审定':'视觉 OCR 候选 · 代理核对，待人工审定';
 $('issues').innerHTML=(r.issues||[]).map(i=>`<div class="issue"><strong>${esc(i.code)}</strong> ${esc(i.message||i.note||'')}</div>`).join('');
 $('issues').innerHTML+=(r.postprocessing?.warnings||[]).map(i=>`<div class="issue"><strong>${esc(i.code)}</strong> ${esc(i.message)}</div>`).join('');
 if(manualDoubt(r))$('issues').innerHTML='<div class="issue">/?：人工存疑。审核过仍计为人工确认，疑问保留。</div>'+$('issues').innerHTML;
 if(isNote(r))$('issues').innerHTML='<div class="issue">本栏是原书说明。来源行仅用于定位，不代表该行调查点的读音。</div>'+$('issues').innerHTML;
 if(sourceConflict(r))$('issues').innerHTML+='<div class="issue">来源已更新：当前显示最新来源原值。旧修订不再作为当前值或已确认状态，已保留在修订历史；请重新核查并保存。</div>';
 updateEvidence();
 const draftConflict=draft&&(draft._expectedRevision!==(reviews[r.record_id]?.revision||null)||draft._baseFingerprint!==r.base_fingerprint);
 $('save-message').textContent=draftConflict?'草稿基于较早的修订或来源；已保留草稿，请比较最新记录后处理冲突。':draft?'有未保存草稿，切换词目会暂存在本页内存；关闭网页前请保存。':sourceConflict(r)?'需重新校对：已显示更新后的来源值，旧确认已失效。':rev?`已保存 · ${rev.timestamp}`:'尚无修订。原有来源值完整保留。';
 dirty=false;editingState();
 if(!$('page-view').hidden){document.querySelector('.inspector').scrollTop=0;requestAnimationFrame(centerPageSelection);}
}
async function save(action){
 if(!online||!selected||$('save').disabled)return;const r=selected,draft=localDrafts.get(r.record_id), body={...form(),action,record_id:r.record_id,base_fingerprint:draft?draft._baseFingerprint:r.base_fingerprint,expected_revision:draft?draft._expectedRevision:(reviews[r.record_id]?.revision||null)};
 saving=true;editingState();
 try{const response=await fetch('/api/reviews',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});const result=await response.json();if(!response.ok)throw new Error(result.error||'保存失败');reviews[r.record_id]=result;detailCache.delete(r.record_id);detailFlight?.controller.abort();detailFlight=null;localDrafts.delete(r.record_id);dirty=false;sessionStorage.setItem('yi-reviewer',body.reviewer);await renderWords();$('save-message').textContent=action==='confirm'?(result.manual_uncertainty?'已人工确认，/?存疑标记已保留。':'已确认人工校对，并追加修订记录。'):'草稿已写入修订记录。';}
 catch(error){$('save-message').textContent=`保存未完成：${error.message}`;}
 finally{saving=false;editingState();}
}
async function init(){
 loading=true;editingState();
 const fullPage=document.createElement('a');fullPage.id='full-page';fullPage.target='_blank';fullPage.rel='noopener';fullPage.textContent='打开全尺寸原图 ↗';$('page-view').querySelector('p').append(' ',fullPage);
 const positionHint=document.createElement('p');positionHint.id='page-position';positionHint.hidden=true;positionHint.textContent='已定位当前格，可上下滚动查看原页';$('page-view').before(positionHint);
 for(const k of ['text_status','diacritic_status','tone_status'])$(k).innerHTML=Object.entries(labels).map(([v,t])=>`<option value="${v}">${t}</option>`).join('');
 try{if(location.protocol==='file:')throw Error('请通过“启动校对”打开本机HTTP校对台。');bootstrap=await getJSON('/api/bootstrap');online=true;}
 catch(error){loading=false;$('connection').textContent=`无法连接校对服务：${error.message}`;$('connection').classList.add('offline');$('review-progress-text').textContent='请启动本地校对服务';document.querySelectorAll('.exports a').forEach(a=>a.removeAttribute('href'));$('value').readOnly=$('note').readOnly=true;editingState();return;}
 const pageFilter=document.createElement('select');pageFilter.id='page-filter';pageFilter.setAttribute('aria-label','按原书页定位');
 pageFilter.innerHTML='<option value="all">全部页面</option>'+bootstrap.pages.map(p=>`<option value="${p.pdf_page}">正文 ${p.printed_page} 页 · PDF ${p.pdf_page}</option>`).join('');$('source').before(pageFilter);
 $('source').querySelector('[value="ocr"]').textContent='OCR 词汇';$('source').insertAdjacentHTML('beforeend','<option value="notes">原书独立说明</option>');
 document.querySelector('thead th').textContent='调查点 / 来源行';
 connectionMessage();
 $('search').addEventListener('input',()=>{clearTimeout(searchTimer);searchTimer=setTimeout(()=>renderWords(),250);});
 ['source','filter','page-filter','exclude-blank'].forEach(k=>$(k).addEventListener('change',()=>{clearTimeout(searchTimer);renderWords();}));
 $('index-previous').onclick=()=>renderWords({offset:Math.max(0,indexPage.offset-indexPage.limit),keepSelection:false});
 $('index-next').onclick=()=>renderWords({offset:indexPage.offset+indexPage.limit,keepSelection:false});
 for(const id of ['sources','history'])$(id).closest('details').addEventListener('toggle',()=>{if(evidenceIsOpen())ensureEvidence();else{detailFlight?.controller.abort();detailFlight=null;}});
 ['value','note','reviewer','text_status','diacritic_status','tone_status'].forEach(k=>$(k).addEventListener('input',()=>{if(k==='value'&&$('value').value.includes('\u0331')){const t=$('value'),a=t.selectionStart,b=t.selectionEnd;t.value=t.value.replaceAll('\u0331','\u0320');t.setSelectionRange(a,b);}dirty=true;$('save-message').textContent='尚未保存。';}));
 $('save').onclick=()=>save('draft');$('confirm').onclick=()=>save('confirm');
 $('crop-tab').onclick=()=>showPage(false);$('page-tab').onclick=()=>showPage(true);
 $('page').addEventListener('load',()=>{if(!$('page-view').hidden)centerPageSelection();});
 $('previous').onclick=()=>moveWord(-1);$('next').onclick=()=>moveWord(1);
 setupIpaPalette();
 window.addEventListener('beforeunload',e=>{if(dirty||localDrafts.size){e.preventDefault();e.returnValue='';}});
 document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='s'){e.preventDefault();if(!e.repeat)save('draft');return;}if(['INPUT','TEXTAREA','SELECT'].includes(document.activeElement.tagName))return;if(e.key==='ArrowDown'||e.key==='ArrowUp'){const rows=visible.filter(r=>r.book_entry_id===word),i=rows.findIndex(r=>r.record_id===selected?.record_id);const r=rows[i+(e.key==='ArrowDown'?1:-1)];if(r){e.preventDefault();select(r);document.querySelector('#cells tr.selected')?.scrollIntoView({block:'nearest'});}}});
 await renderWords({locateFirstPending:true});
}
function centerPageSelection(){
 if(!selected||$('page-view').hidden)return;
 const r=selected,view=$('page-view'),stage=view.querySelector('.page-stage'),width=r.image_size?.[0];
 if(!width||!stage.clientWidth)return;
 let polygon=r.polygon_image;
 if(!polygon&&r.bbox_image){const [x,y,xx,yy]=r.bbox_image;polygon=[[x,y],[xx,yy]];}
 if(!polygon?.length)return;
 const cy=polygon.reduce((sum,p)=>sum+p[1],0)/polygon.length;
 const scale=stage.clientWidth/width;
 // The page polygon remains in original pixels; only viewport scroll changes.
 const stageTop=stage.getBoundingClientRect().top-view.getBoundingClientRect().top+view.scrollTop;
 view.scrollTop=Math.max(0,stageTop+cy*scale-view.clientHeight/2);
 $('page-tab').title='已定位当前格，可上下滚动查看原页';
 $('page-position').textContent='已定位当前格，可上下滚动查看原页';
}
function setPageImage(){if(selected){const src=asset(selected.page_image);if($('page').getAttribute('src')!==src)$('page').src=src;}}
function showPage(show){$('page-view').hidden=!show;$('crop-view').hidden=show;$('page-tab').classList.toggle('active',show);$('crop-tab').classList.toggle('active',!show);$('page-position').hidden=!show;if(show){setPageImage();document.querySelector('.inspector').scrollTop=0;requestAnimationFrame(centerPageSelection);}}
function moveWord(delta){if(!word||loading)return;const i=wordSummaries.findIndex(r=>r.book_entry_id===word),next=wordSummaries[i+delta];if(next)loadWord(next.book_entry_id);else renderWords({navigate:delta>0?'next':'previous'});}
init();
