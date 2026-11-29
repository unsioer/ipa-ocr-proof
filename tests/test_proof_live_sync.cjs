const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const test = require('node:test');

test('shared confirmation updates the table and keeps the edited value and base revision', async () => {
  const elements = new Map();
  const element = id => {
    if (!elements.has(id)) elements.set(id, {value:'', querySelectorAll:()=>[]});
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
