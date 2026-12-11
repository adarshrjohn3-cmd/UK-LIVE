// Run with: node tests/analytics.test.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const src = fs.readFileSync(require('node:path').join(__dirname, '../site/assets/analytics.js'), 'utf8');
const id = 'G-TEST999999';  // Test-only ID; the mocked loader never makes a network request.
const key = 'uklivebrief.analytics.v1';
function element(tag) {
  return {
    tag, attrs:{}, dataset:{}, handlers:{}, children:[],
    append(node){ this.children.push(node); },
    setAttribute(name,val){ this.attrs[name]=val; },
    addEventListener(name,fn){ this.handlers[name]=fn; },
    click(){ this.handlers.click(); },
    focus(){ this.focused=true; },
    querySelector(){ return this.querySelectorAll()[0]; },
    querySelectorAll(){ return (this.buttons ||= ['accept','reject'].map(choice=>({ ...element('button'),dataset:{choice} }))); },
  };
}
function open({protocol='https:', hostname='www.uklivebrief.co.uk', choice, valid=true, storage} = {}) {
  const record = new Map(choice ? [[key, JSON.stringify({choice, until:Date.now()+(valid ? 90000 : -90000)})]] : []);
  const metadata = {
    consent:record, title:'Example story', cookie:'_ga=ABC; _ga_TEST999999=DEF; unrelated=keep',
    referrer:'https://example.test/path?secret=visible#hash',
    currentScript:{src:protocol+'//'+hostname+'/assets/analytics.js',dataset:{measurementId:id}},
  };
  const cookies=[];
  let reloads=0;
  const listeners={};
  const head=element('head'), body=element('body'), footer=element('footer');
  const document={
    ...metadata, head, body, createElement:element, querySelector:()=>footer,
    get cookie(){ return metadata.cookie; },
    set cookie(x){ cookies.push(x); },
  };
  const location={
    protocol, hostname, origin:protocol+'//'+hostname, pathname:'/stories/story.html',
    href:protocol+'//'+hostname+'/stories/story.html?private=abc#ref',
    reload(){ reloads++; },
  };
  const window={addEventListener(name,fn){ listeners[name]=fn; }};
  const localStorage=storage || {getItem:k=>record.get(k)||null,setItem:(k,v)=>record.set(k,v)};
  vm.runInNewContext(src,{URL,document,location,window,localStorage});
  return {head, body, footer, window, record, cookies, listeners, get reloads(){return reloads;}};
}
for (const options of [{hostname:'adarshrjohn3-cmd.github.io'},{protocol:'http:'}]) {
  const result=open({...options,choice:'accept'});
  assert.equal(result.body.children.length, 0);
  assert.equal(result.head.children.length, 0);
  assert.equal(result.window.dataLayer, undefined);
}
const run=open();
const panel=run.body.children[0];
const [accept,reject]=panel.querySelectorAll();
assert.equal(panel.hidden,false);
assert.equal(run.head.children.length,0);
assert.equal(run.window.dataLayer,undefined);
reject.click();
assert.equal(run.head.children.length,0);
assert.equal(run.window.dataLayer,undefined);
assert.equal(JSON.parse(run.record.get(key)).choice,'reject');
assert.equal(panel.hidden,true);
run.footer.children[0].click();
assert.equal(panel.hidden,false);
accept.click();
assert.equal(run.head.children.length,1);
assert.equal(run.head.children[0].referrerPolicy,'no-referrer');
const queue=Array.from(run.window.dataLayer, item=>Array.from(item));
assert.deepEqual(queue.filter(item=>item[0]==='event').map(item=>item[1]),['page_view']);
assert.equal(queue.find(item=>item[0]==='config')[2].allow_google_signals,false);
assert.equal(queue.find(item=>item[0]==='config')[2].allow_ad_personalization_signals,false);
assert.equal(queue.find(item=>item[0]==='config')[2].send_page_view,false);
assert.equal(queue.find(item=>item[0]==='consent' && item[1]==='update')[2].ad_storage,'denied');
const fields=queue.find(item=>item[0]==='event')[2];
assert.equal(fields.page_location,'https://www.uklivebrief.co.uk/stories/story.html');
assert.equal(fields.page_referrer,'https://example.test');
assert(!JSON.stringify(queue).match(/secret=visible|private=abc|#hash|#ref/));
run.footer.children[0].click();
reject.click();
assert.equal(run.window['ga-disable-'+id],true);
assert.equal(run.reloads,1);
assert(run.cookies.some(cookie=>cookie.startsWith('_ga=; Max-Age=0')));
assert(run.cookies.every(cookie=>!cookie.includes('unrelated')));
assert.equal(JSON.parse(run.record.get(key)).choice,'reject');
assert.equal(open({choice:'reject'}).head.children.length,0);
assert.equal(open({choice:'accept',valid:false}).head.children.length,0);
const accepted=open({choice:'accept'});
assert.equal(accepted.head.children.length,1);
accepted.record.set(key,JSON.stringify({choice:'reject',until:Date.now()+90000}));
accepted.listeners.storage({key});
assert.equal(accepted.reloads,1);
const blockedStorage=open({storage:{getItem(){throw Error('blocked');},setItem(){throw Error('blocked');}}});
assert.equal(blockedStorage.head.children.length,0);
blockedStorage.body.children[0].querySelectorAll()[0].click();
assert.equal(blockedStorage.head.children.length,1);
console.log('Consent smoke tests passed: no pre-consent loads, accept/reject, withdrawal, persistence, allowlist and privacy fields');
