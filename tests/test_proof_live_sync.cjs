const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const test = require('node:test');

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
      {record_id:'r',headword:'天',pdf_page:25,activity:'editing'},
      {record_id:'s',headword:'地',pdf_page:26,activity:'viewing'}]}]});
  `,context);
  assert.equal(entries.length,1);
  assert.equal(element('presence-count').textContent,'在线 2 人');
  assert.match(entries[0].textContent,/同事（reader）.*天.*地/);
});

test('page jump follows the active word and validates corpus ranges before browsing', () => {
  const button={};
  const input={setCustomValidity(value){this.error=value;},addEventListener(){},reportValidity(){}};
  const form={querySelector:()=>button};
  const elements={'jump-page':input,'jump-form':form,'jump-status':{},'jump-help':{}};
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
  vm.runInContext('syncJumpPage(null)',context);
  assert.equal(input.value,'');
});
