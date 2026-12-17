const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const test = require('node:test');

test('shared revision refreshes index fractions without reloading the selected word', async () => {
  const elements = new Map();
  const element = id => {
    if (!elements.has(id)) elements.set(id, {value:'', querySelectorAll:()=>[]});
    return elements.get(id);
  };
  const context = vm.createContext({window:{},document:{querySelector:()=>null,getElementById:element},
    URLSearchParams,AbortSignal});
  const source = readFileSync(path.join(__dirname,'../proof/app.js'),'utf8');
  vm.runInContext(source.replace(/init\(\);\s*$/, ''), context);
  await vm.runInContext(`
    word='002-1'; dirty=true; sharedVersion=2; indexSharedVersion=1;
    editingState=()=>{}; loadWord=()=>{throw Error('unexpected navigation');};
    getJSON=async()=>({shared_version:2,words:[{book_entry_id:word,headword_raw:'天',remaining:2,nonempty:3}],
      cell_count:3,word_count:1,offset:0,limit:100,progress:{confirmed:1,total:3}});
    syncWordIndex(2);
  `,context);
  assert.match(element('words').innerHTML,/2\/3/);
  assert.equal(element('review-progress-bar').value,1);
  assert.equal(vm.runInContext('dirty && word === "002-1" && indexSharedVersion === 2',context),true);
});

test('input normalization decomposes NFD and adjusts the selection', () => {
  const context = vm.createContext({window:{},document:{querySelector:()=>null}});
  const source = readFileSync(path.join(__dirname,'../proof/app.js'),'utf8');
  vm.runInContext(source.replace(/init\(\);\s*$/, ''),context);
  const run = code => vm.runInContext(code,context);
  assert.equal(run("JSON.stringify(normalizeIpaInput('õ³³',[1,2]))"),
    JSON.stringify(['o\u0303³³',2,3]));
  assert.equal(run("normalizeIpaInput('^ũʦ$',null,{ipa:false})"),'^u\u0303ʦ$');
  assert.equal(run("normalizeIpaInput('õ\u0331ʦ')"),'o\u0320\u0303ts');
  assert.equal(run("normalizeIpaInput('^u\u0331$',null,{ipa:false})"),'^u\u0320$');
  assert.equal(run("normalizeCurrentReading('u\u0331³³')"),'u\u0320³³');
  assert.equal(run("normalizeIpaInput('ə̠˞ ə˞̠ ɚ̠ ə˞ ɚ')"),'ɚ̠ ɚ̠ ɚ̠ ɚ ɚ');
  assert.equal(run("JSON.stringify(normalizeIpaInput('ə˞̠³',[3,4]))"),JSON.stringify(['ɚ̠³',2,3]));
});

test('undo to saved input clears the unsaved badge and keeps saved drafts discardable', () => {
  const elements = new Map();
  const element = id => {
    if (!elements.has(id)) elements.set(id, {value:'', checked:false, querySelector:()=>null});
    return elements.get(id);
  };
  const context = vm.createContext({window:{},document:{querySelector:()=>({}),getElementById:element}});
  const source = readFileSync(path.join(__dirname,'../proof/app.js'),'utf8');
  vm.runInContext(source.replace(/init\(\);\s*$/, ''), context);
  const run = code => vm.runInContext(code, context);
  run(`
    selected={record_id:'r',base_fingerprint:'f'};online=true;
    reviews.r={action:'confirm',base_fingerprint:'f',value:'mu³³'};
    updateCellNav=()=>{};schedulePresence=()=>{};
    $('page-view').hidden=true;$('crop').hidden=true;
    $('value').value='mu³³';savedForm=form();
    $('value').value='mu³⁵';updateDraftState();
  `);
  assert.equal(element('discard-draft').disabled,false);
  assert.match(element('save-message').textContent,/mu³³.*→.*mu³⁵/);
  assert.equal(element('cell-status').textContent,'人工确认 · 未保存草稿');
  run("localDrafts.set('r',form());$('value').value='mu³³';updateDraftState();");
  assert.equal(run('dirty||localDrafts.has("r")'),false);
  assert.equal(element('discard-draft').disabled,true);
  assert.equal(element('cell-status').textContent,'人工确认');
  run("personalDrafts.r=form();updateDraftState();");
  assert.equal(element('discard-draft').disabled,false);
  assert.equal(element('cell-status').textContent,'人工确认 · 我的草稿');
});

test('shared confirmation updates the table and keeps the edited value and base revision', async () => {
  const elements = new Map();
  const element = id => {
    if (!elements.has(id)) elements.set(id, {value:'', querySelector:()=>null, querySelectorAll:()=>[]});
    return elements.get(id);
  };
  const context = vm.createContext({window:{},document:{querySelector:()=>null,getElementById:element},
    URLSearchParams,AbortSignal});
  const source = readFileSync(path.join(__dirname,'../proof/app.js'),'utf8');
  vm.runInContext(source.replace(/init\(\);\s*$/, ''), context);
  element('value').value='正在输入的 IPA';
  await vm.runInContext(`
    word='002-1';selected={record_id:'r',book_entry_id:word,base_fingerprint:'f',corpus_version:'c'};
    records=visible=[selected];sharedVersion=0;dirty=true;
    updateEvidence=()=>{};
    getJSON=async()=>({records:[],reviews:{},drafts:{},corpus_version:'c',shared_version:1,
      pinned_review:{revision:'new',base_fingerprint:'f',action:'confirm',value:'另一人已确认'}});
    syncSharedWord(1);
  `,context);
  assert.match(element('cells').innerHTML,/人工确认 · 未保存草稿/);
  assert.equal(element('cell-status').textContent,'人工确认 · 未保存草稿');
  assert.equal(element('cell-status').className,'badge good');
  assert.equal(element('value').value,'正在输入的 IPA');
  assert.equal(vm.runInContext("localDrafts.get('r')._expectedRevision",context),null);
  assert.equal(vm.runInContext("reviews.r.revision",context),'new');
  assert.equal(element('compare-latest').hidden,false);
  await vm.runInContext(`
    localDrafts.clear();const dataForReader={...selected};updateSelection=()=>{$('value').value=currentReview(selected).value;};
    getJSON=async()=>({records:[dataForReader],reviews:{r:{revision:'newer',base_fingerprint:'f',action:'confirm',value:'共享读音'}},
      drafts:{},corpus_version:'c',shared_version:2});
    syncSharedWord(2);
  `, context);
  assert.match(element('cells').innerHTML,/人工确认</);
  assert.equal(element('cell-status').textContent,'人工确认');
  assert.equal(element('value').value,'共享读音');
  context.document.createElement=()=>({});
  let entries;
  element('presence-peers').replaceChildren=(...nodes)=>{entries=nodes;};
  vm.runInContext(`
    renderPresence({online_count:2,peers:[{name:'同事',id:'reader',cells:[
      {record_id:'r',headword:'天',printed_page:2,pdf_page:25,activity:'editing'},
      {record_id:'s',headword:'地',pdf_page:26,activity:'viewing'}]}]});
  `,context);
  assert.equal(entries.length,1);
  assert.equal(element('presence-count').textContent,'在线 2 人');
  assert.match(entries[0].textContent,/同事（reader）.*天.*地/);
  assert.match(entries[0].textContent,/正文2 PDF25/);
  assert.match(entries[0].textContent,/地.*PDF26/);
});

test('page jump follows the active word and validates corpus ranges before browsing', () => {
  const button={};
  const input={setCustomValidity(value){this.error=value;},addEventListener(){},reportValidity(){}};
  const form={querySelector:()=>button};
  const elements={'jump-page':input,'jump-form':form,'jump-status':{},'jump-help':{},'jump-pending':{}};
  const context=vm.createContext({window:{},document:{querySelector:()=>null,getElementById:id=>elements[id]},clearTimeout});
  const source=readFileSync(path.join(__dirname,'../proof/app.js'),'utf8');
  vm.runInContext(source.replace(/init\(\);\s*$/,''),context);
  vm.runInContext("setupPageJump([2,3,5].map(printed_page=>({printed_page})));syncJumpPage({printed_page:3});renderWords=options=>window.jump=options.jumpPage;",context);
  assert.equal(String(input.value),'3');
  assert.match(elements['jump-help'].textContent,/2–3、5/);
  for(const value of ['','1','4','6','2.0','2e0','-2']){
    input.value=value;
    form.onsubmit({preventDefault(){}});
    assert.ok(input.error);
    assert.equal(context.window.jump,undefined);
  }
  input.value='005';
  form.onsubmit({preventDefault(){}});
  assert.equal(context.window.jump,'5');
  vm.runInContext("selected={record_id:'r3'};indexPage.offset=100;renderWords=options=>window.pending=options;",context);
  elements['jump-pending'].onclick();
  assert.equal(context.window.pending.afterConfirm,'r3');
  assert.equal(context.window.pending.offset,100);
  assert.equal(context.window.pending.pendingJump,true);
  vm.runInContext('syncJumpPage(null)',context);
  assert.equal(input.value,'');
});

test('confirmation requires visible evidence for this record; drafts remain enabled', async () => {
  const nodes=new Map();
  function element(id){
    if(!nodes.has(id))nodes.set(id,{hidden:false,dataset:{},getAttribute(){return this.src;}});
    return nodes.get(id);
  }
  const context=vm.createContext({window:{},document:{querySelector:()=>null,getElementById:element}});
  const source=readFileSync(path.join(__dirname,'../proof/app.js'),'utf8');
  vm.runInContext(source.replace(/init\(\);\s*$/,''),context);
  const run=s=>vm.runInContext(s,context);
  run("online=true;selected={record_id:'r',crop_path:'c.png',page_image:'p.png'}");
  element('page-view').hidden=true;
  function check(disabled){
    run('editingState()');
    assert.equal(element('confirm').disabled,disabled);
    assert.equal(element('save').disabled,false);
  }
  check(true);
  await run("save('confirm')");
  Object.assign(element('crop'),{complete:true,naturalWidth:10,src:'../wrong.png'});
  check(true);
  element('crop').src='../c.png';check(false);
  element('crop').hidden=true;check(true);
  element('page-view').hidden=false;
  Object.assign(element('page'),{complete:true,naturalWidth:10,src:'../p.png'});
  element('page').dataset.locatedRecord='old';check(true);
  element('page').dataset.locatedRecord='r';check(false);
});

test('saving a private draft updates the word without requesting an index', async () => {
  const elements=new Map();
  function element(id){
    if(!elements.has(id))elements.set(id,{value:'',hidden:false,disabled:false});
    return elements.get(id);
  }
  const requests=[];
  const context=vm.createContext({window:{},document:{querySelector:()=>({}),getElementById:element},
    fetch:async url=>{requests.push(url);return {ok:true,json:async()=>({revision:'saved',value:'draft'})};}});
  const source=readFileSync(path.join(__dirname,'../proof/app.js'),'utf8');
  vm.runInContext(source.replace(/init\(\);\s*$/,''),context);
  await vm.runInContext(`
    online=true;word='word';selected={book_entry_id:word,record_id:'r'};
    editingState=()=>{};renderCells=()=>{window.rendered=true;};
    renderWords=()=>{throw Error('unexpected full index refresh')};
    save('draft')
  `,context);
  assert.deepEqual(requests,['../api/reviews']);
  assert.equal(vm.runInContext('personalDrafts.r.revision',context),'saved');
  assert.equal(context.window.rendered,true);
});

test('preloaded evidence is used only for the matching record and corpus', async () => {
  const nodes=new Map();
  class MockImage {
    constructor(){this.dataset={};this.complete=true;this.naturalWidth=12;}
    getAttribute(name){return this[name]||null;}
    replaceWith(next){nodes.set(this.id,next);}
    addEventListener(){}
  }
  const node=id=>{
    if(!nodes.has(id))nodes.set(id,Object.assign(new MockImage(),{id}));
    return nodes.get(id);
  };
  let scheduled;
  const context=vm.createContext({window:{},document:{querySelector:()=>({}),getElementById:node,
    createElement:()=>new MockImage()},Image:MockImage,clearTimeout(){},setTimeout(fn){scheduled=fn;}});
  const source=readFileSync(path.join(__dirname,'../proof/app.js'),'utf8');
  const run=code=>vm.runInContext(code,context);
  run(source.replace(/init\(\);\s*$/,''));
  run(`
    editingState=()=>{};
    visible=[{record_id:'a',corpus_version:'v'},{record_id:'b',base_fingerprint:'f'},
             {record_id:'c',crop_path:'c.png',corpus_version:'v'}];
    reviews.b={action:'confirm',base_fingerprint:'f'};
    selected=visible[0];scheduleNextCrop();
  `);
  await scheduled();
  assert.equal(run('nextCrop.id'),'c');
  const warm=run('nextCrop.image');
  run("selected=visible[2];setEvidenceImage('crop','c.png')");
  assert.equal(node('crop'),warm);
  assert.equal(node('crop').hidden,false);
  run("selected=visible[0];scheduleNextCrop()");
  await scheduled();
  const stale=run('nextCrop.image');
  run("setEvidenceImage('crop',null);selected={...visible[2],corpus_version:'new'};setEvidenceImage('crop','c.png')");
  assert.notEqual(node('crop'),stale);
  assert.equal(node('crop').hidden,true);
});

test('combined navigation consumes the returned word without a second fetch',async()=>{
  const elements=new Map();
  const node=id=>{if(!elements.has(id))elements.set(id,{value:'',querySelectorAll:()=>[]});return elements.get(id);};
  const context=vm.createContext({window:{},document:{querySelector:()=>({}),getElementById:node},
    URLSearchParams,AbortController});
  const run=code=>vm.runInContext(code,context);
  run(readFileSync(path.join(__dirname,'../proof/app.js'),'utf8').replace(/init\(\);\s*$/,''));
  const result=await run(`
    clearEvidenceImages=editingState=syncJumpPage=connectionMessage=renderCells=()=>{};
    getJSON=async()=>{throw Error('unexpected second fetch')};
    loadWord('w','r',0,new URLSearchParams(),true,false,{
      records:[{record_id:'r'}],reviews:{},drafts:{},shared_version:12,corpus_version:'v'})
  `);
  assert.equal(result,true);
  assert.equal(run('selected.record_id'),'r');
  assert.equal(run('sharedVersion'),12);
});
