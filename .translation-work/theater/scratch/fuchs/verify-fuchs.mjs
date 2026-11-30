import assert from 'node:assert/strict';
import {dirname, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {launchOfflineSite,origin} from '../../../../../test/e2e/offline-site.mjs';
const base=dirname(fileURLToPath(import.meta.url)), slug='die-revolution-des-theaters';
const local=origin+'/books/'+slug+'/';
const browser=await launchOfflineSite();
try {
for(const width of [1280,390,320]){
 const p=await browser.newPage({viewport:{width,height:900},isMobile:width<600,hasTouch:width<600,reducedMotion:'reduce'});
 p.setDefaultTimeout(12000);
 const errors=[];
 p.on('pageerror',e=>errors.push(e.message));
 p.on('response',r=>{if(r.status()>=400&&r.url().startsWith(origin)) errors.push(r.status()+' '+r.url())});
 await p.addInitScript(()=>{
   window.speech=[];
   Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>[{lang:'ja-JP',localService:true}],speak:u=>{window.speech.push(u);u.onstart?.();},cancel(){},pause(){},resume(){}}});
   window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};
 });
 if(width!==320){
   assert.equal((await p.goto(origin)).status(),200);
   const search=p.locator('#formal-search-input');
   await search.fill(width===390?'演劇の革命':'Die Revolution des Theaters');
   await p.locator('#formal-book-grid a[href="/books/'+slug+'/"]').click();
   await p.waitForURL(local);
 } else assert.equal((await p.goto(local)).status(),200);
 assert.match(await p.title(),/演劇の革命.*Die Revolution des Theaters/);
 const cover=p.locator('img[src$="cover-fuchs-1909.png"]');
 await cover.evaluate(i=>i.decode());
 assert.deepEqual(await cover.evaluate(i=>[i.naturalWidth,i.naturalHeight]),[1200,1800]);
 await cover.screenshot({path:resolve(base,'reader-cover-'+width+'.png')});
 assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 const structural=await p.evaluate(()=>{
   const c=document.querySelector('#selected-content');
   const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);
   const a=[...c.querySelectorAll('a[href^="#"]')];
   const note=c.querySelector('#appendix-p109 a[role=doc-noteref]');
   const heard=window.NihonjinbunBookSpeech.collect(c);
   const noteOn=window.NihonjinbunBookSpeech.collect(c,{includeNotes:true});
   const idFor=u=>u.element.closest('[data-yaml-unit]')?.id;
   return {units:c.querySelectorAll('[data-yaml-unit]').length,ids:ids.length,distinct:new Set(ids).size,
      missing:a.filter(x=>!document.getElementById(x.hash.slice(1))).map(x=>x.hash),
      toc:[...c.querySelectorAll('#contents [data-yaml-unit] a[href^="#"]')].map(x=>x.hash),
      notes:c.querySelectorAll('[role=doc-noteref]').length,backs:c.querySelectorAll('[role=doc-backlink]').length,
      noteId: note?.id, noteTarget:note?.hash,
      page171:!!c.querySelector('#plate-206-editorial a[href="#chapter-06-p005"]'),
      scope:c.textContent.includes('五つの発言'), heidelberg:!!c.querySelector('a[href="https://digi.ub.uni-heidelberg.de/diglit/kk1908/0465"]'),
      readFirst:heard.slice(0,2).map(x=>[idFor(x),x.text]),
      preserved:['chapter-03-p010','chapter-03-p021','chapter-04-p027'].map(id=>[id,heard.filter(u=>idFor(u)===id).map(x=>x.text).join('')]),
      noteOff:!heard.some(x=>x.element.closest('#appendix-p109-translator-note-body')),
      noteOn:noteOn.some(x=>x.element.closest('#appendix-p109-translator-note-body'))};
 });
 console.log(JSON.stringify({width,units:structural.units,ids:structural.ids,toc:structural.toc.length,notes:structural.notes,noteTarget:structural.noteTarget,page171:structural.page171,heading:structural.readFirst[0][1]}));
 assert.equal(structural.units,575);
 assert.equal(structural.ids,structural.distinct);
 assert.deepEqual(structural.missing,[]);
 assert.equal(structural.toc.length,11);
 assert.equal(structural.notes,19);assert.equal(structural.backs,19);
 assert.ok(structural.page171&&structural.scope&&structural.heidelberg&&structural.noteOff&&structural.noteOn);
 assert.deepEqual(structural.readFirst[0],['chapter-01-heading','I. 文化の問題としての演劇']);
 assert.equal(structural.readFirst[1][0],'chapter-01-p001');
 assert.match(structural.readFirst[1][1],/^なぜ劇場なのか。/);
 assert.ok(structural.preserved.every(x=>x[1].length>10));
 assert.match(structural.preserved[2][1],/霊は控えめに、自分は「天使」だと言う/);
 const figs=p.locator('figure.yaml-book-figure img');
 assert.equal(await figs.count(),17);
 for(const fig of await figs.all()){
   await fig.scrollIntoViewIfNeeded(); await fig.evaluate(i=>i.decode());
   assert.ok(await fig.evaluate(i=>i.complete&&i.naturalWidth>0&&i.naturalHeight>0&&i.alt.trim().length>4&&i.closest('figure').querySelector('figcaption').textContent.trim().length>4&&i.getBoundingClientRect().right<=innerWidth+1));
 }
 await figs.nth(13).screenshot({path:resolve(base,'reader-figure-'+width+'.png')});
 const ref=p.locator('#appendix-p109 a[role=doc-noteref]');
 await ref.focus(); await ref.press('Enter');
 await p.waitForURL(local+structural.noteTarget);
 const back=p.locator('a[role=doc-backlink][href="#'+'reader-ref-appendix-p109-translator-note-link'+'"]');
 await back.focus(); await back.press('Enter');
 await p.waitForURL(local+'#'+'reader-ref-appendix-p109-translator-note-link');
 const to='#chapter-09-heading';
 assert.ok(structural.toc.includes(to));
 await p.locator('#contents a[href="'+to+'"]').click();
 await p.waitForURL(local+to);
 await p.goto(local+'#preface-heading');
 if(width<600) await p.locator('#reader-floating-toggle').click();
 await p.getByRole('button',{name:'読み上げる',exact:true}).click();
 await p.waitForFunction(()=>window.speech.length>0);
 let spoken=await p.evaluate(()=>window.speech.map(u=>[u.text,u.lang]));
 for(let n=0;n<4&&!spoken.some(x=>x[0].startsWith('なぜ劇場なのか。'));n++){
   await p.evaluate(()=>window.speech.at(-1).onend?.());
   await p.waitForFunction(n=>window.speech.length>n,spoken.length);
   spoken=await p.evaluate(()=>window.speech.map(u=>[u.text,u.lang]));
 }
 const next=spoken.findIndex(x=>x[0].startsWith('なぜ劇場なのか。'));
 assert.ok(next>0,JSON.stringify(spoken));
 assert.equal(spoken.slice(0,next).map(x=>x[0]).join(' ').replace(/\s+/g,' ').trim(),'I. 文化の問題としての演劇');
 assert.ok(spoken.every(x=>x[1]==='ja-JP'));
 assert.deepEqual(errors,[]);
 console.log(JSON.stringify({width,figures:17,playedThroughMock:spoken.map(x=>x[0].slice(0,32)),keyboardRoundTrip:true}));
 await p.close();
}
} finally {await browser.close();}
