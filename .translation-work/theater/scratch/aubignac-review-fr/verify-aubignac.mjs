import assert from 'node:assert/strict';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {launchOfflineSite,origin} from '../../../../../test/e2e/offline-site.mjs';

const base=dirname(fileURLToPath(import.meta.url));
const slug='la-pratique-du-theatre';
const story=origin+'/books/'+slug+'/';
const browser=await launchOfflineSite();
try {
 for (const width of [1280,390,320]) {
  const p=await browser.newPage({viewport:{width,height:900},isMobile:width<600,hasTouch:width<600,reducedMotion:'reduce'});
  p.setDefaultTimeout(12000);
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  p.on('response',r=>{if(r.status()>=400 && r.url().startsWith(origin))errors.push(r.status()+' '+r.url())});
  await p.addInitScript(()=>{
   window.testSpoken=[];
   Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>[{lang:'ja-JP',localService:true}],speak:u=>{window.testSpoken.push(u);u.onstart?.()},cancel(){},pause(){},resume(){}}});
   window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};
  });
  if(width!==320){
   assert.equal((await p.goto(origin)).status(),200);
   const search=p.locator('#formal-search-input');
   await search.fill(width===390?'ドービニャック':'La Pratique du Theatre');
   const hit=p.locator('#formal-book-grid a[href="/books/'+slug+'/"]');
   await hit.click(); await p.waitForURL(story);
  }else{assert.equal((await p.goto(story)).status(),200)}
  assert.match(await p.title(),/演劇実践論.*La Pratique du Theatre/);
  const image=p.locator('img[src$="/cover.webp"]').first();
  await image.evaluate(x=>x.decode());
  assert.deepEqual(await image.evaluate(x=>[x.naturalWidth,x.naturalHeight]),[1024,1536]);
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  await image.screenshot({path:resolve(base,'reader-cover-'+width+'.png')});
  const records=await p.evaluate(()=>{
   const c=document.querySelector('#selected-content');
   const ids=[...document.querySelectorAll('[id]')].map(x=>x.id);
   const toc=[...c.querySelectorAll('[id^="reader-ref-aubignac-toc-ref-"] + a')];
   const links=[...c.querySelectorAll('a[href^="#"]')];
   const notes=[...c.querySelectorAll('a[role=doc-noteref]')];
   const backs=[...c.querySelectorAll('a[role=doc-backlink]')];
   const omit=c.querySelector('#aubignac-0798 a[role=doc-noteref]');
   const heard=window.NihonjinbunBookSpeech.collect(c);
   const noteOn=window.NihonjinbunBookSpeech.collect(c,{includeNotes:true});
   const unit=(u)=>u.element.closest('[data-yaml-unit]')?.id;
   return {n:c.querySelectorAll('[data-yaml-unit]').length,ids:ids.length,unique:new Set(ids).size,
     unresolved:links.filter(l=>!document.getElementById(l.hash.slice(1))).map(l=>l.hash),
     toc:toc.map(a=>a.hash),notes:notes.length,backs:backs.length,
     omit:omit?.hash,noteId:omit?.previousElementSibling?.id,
     scope:c.textContent.includes('〔細部省略〕'),
     noteOff:!heard.some(u=>unit(u)==='aubignac-0799'),
     noteOn:noteOn.some(u=>unit(u)==='aubignac-0799'),
     starts:heard.slice(0,7).map(u=>[unit(u),u.text]),
     entries:[...document.querySelectorAll('a')].filter(a=>a.getAttribute('href')==='#book1-ch2').map(x=>x.textContent)};
  });
  assert.equal(records.n,909);assert.equal(records.ids,records.unique);assert.deepEqual(records.unresolved,[]);
  assert.equal(records.toc.length,39);assert.ok(records.toc.includes('#aubignac-0080'));assert.ok(records.toc.includes('#aubignac-0826'));
  assert.equal(records.backs,records.notes);assert.ok(records.notes>=180);
  assert.ok(records.scope && records.noteOff && records.noteOn && records.omit && records.noteId);
  assert.deepEqual(records.starts[0],['aubignac-0010','第一章']);
  assert.equal(records.starts[1][0],'aubignac-0011');assert.match(records.starts[1][1],/^本書の序を兼ねて。/);
  assert.ok(records.entries.some(t=>t.includes('二つの著作のねらい')));
  await p.locator('#aubignac-0872 a[href="#aubignac-0080"]').click();
  await p.waitForURL(story+'#aubignac-0080');
  const nr=p.locator('#aubignac-0798 a[role=doc-noteref]');
  await nr.focus(); await nr.press('Enter'); await p.waitForURL(story+records.omit);
  const back=p.locator('a[role=doc-backlink][href="#'+records.noteId+'"]');
  await back.focus(); await back.press('Enter'); await p.waitForURL(story+'#'+records.noteId);
  await p.goto(story+'#'+(width===390?'aubignac-0004':'aubignac-0001'));
  if(width<600) await p.locator('#reader-floating-toggle').click();
  await p.getByRole('button',{name:'読み上げる',exact:true}).click();
  await p.waitForFunction(()=>window.testSpoken.length>0);
  assert.equal(await p.evaluate(()=>window.testSpoken[0].text),'第一章');
  assert.equal(await p.evaluate(()=>window.testSpoken[0].lang),'ja-JP');
  await p.evaluate(()=>window.testSpoken[0].onend?.());
  await p.waitForFunction(()=>window.testSpoken.length>1);
  assert.match(await p.evaluate(()=>window.testSpoken[1].text),/^本書の序を兼ねて。/);
  assert.deepEqual(errors,[]);
  console.log(JSON.stringify({width,units:records.n,originalTocLinks:39,displayedNoteLinks:records.notes,chapters:36,cover:[1024,1536],firstSpeech:records.starts[0][1],secondSpeech:records.starts[1][1].slice(0,19),tocAndNoteRoundTrip:true}));
  await p.close();
 }
}finally{await browser.close()}