/* npm install --prefix /tmp/jk-analytics-test jsdom@30.1.3 --no-audit --no-fund
   NODE_PATH=/tmp/jk-analytics-test/node_modules node tools/test_analytics_dom.cjs
   No resources loader: Google tag and all external requests remain inert. */
const {JSDOM}=require('jsdom'),fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const tick=()=>new Promise(r=>setTimeout(r,10));
async function page(file,opts={}) {
 const dom=new JSDOM(fs.readFileSync(path.join(root,file),'utf8'),{url:(opts.local?'http://127.0.0.1:8847/':'https://jimotokurabe.jp/')+file+(opts.query||''),runScripts:'outside-only',pretendToBeVisual:true});
 const w=dom.window;let copyOK=true,legacyOK=false,copied='';
 if(opts.disabled)w.localStorage.setItem('jk-analytics-disabled','1');
 if(opts.neighbors)w.IntersectionObserver=class {
  constructor(callback){this.callback=callback;}
  observe(target){
   if(target.id!=='neighbors')return;
   this.neighborBand=true;
   w.showNeighborBand=ratio=>this.callback([{isIntersecting:ratio>0,intersectionRatio:ratio}]);
  }
  disconnect(){if(this.neighborBand)w.showNeighborBand=undefined;}
 };
 w.performance.getEntriesByType=()=>[];w.scrollTo=()=>{}; w.print=()=>{};w.HTMLElement.prototype.scrollIntoView=()=>{};w.HTMLDialogElement.prototype.showModal=function(){this.open=true};w.HTMLDialogElement.prototype.close=function(){this.open=false};
 Object.defineProperty(w,'isSecureContext',{value:true});
 w.navigator.clipboard={writeText:async text=>{if(!copyOK)throw Error('denied');copied=text;}};
 w.document.execCommand=()=>legacyOK;
 w.fetch=async url=>{if(opts.failFetch || (opts.failCatalog && String(url).endsWith('/hyogo.json')))throw Error('network');return {ok:true,json:async()=>JSON.parse(fs.readFileSync(path.join(root,new URL(url,w.location).pathname),'utf8'))};};
 for(const script of [...w.document.scripts]) {
  if(script.type==='application/ld+json'||script.type==='application/json')continue;
  if(script.src){const u=new URL(script.src);if(u.origin===w.location.origin){w.eval(fs.readFileSync(path.join(root,u.pathname),'utf8'));if(opts.invalidEstimate && u.pathname.endsWith('transport-cost-engine.js')) w.TransportCost.estimate=()=>null;}}
  else if(script.textContent.trim())w.eval(script.textContent);
 }
 await tick();await tick();
 return {w,dom,events:name=>Array.from(w.dataLayer||[],a=>Array.from(a)).filter(a=>a[0]==='event'&&(!name||a[1]===name)),
 click:async selector=>{const el=w.document.querySelector(selector);assert.ok(el,selector);el.click();await tick();},deny(){copyOK=false;},legacy(){legacyOK=true;},copied:()=>copied};
}
(async()=>{
 const cityFile='hyogo-menkyo-henno/nishinomiya.html';
 const neighbors=await page(cityFile,{neighbors:true,query:'?q=PRIVATE_SEARCH#PRIVATE_HASH'});
 assert.equal(neighbors.events('neighbor_band_view').length,0);
 neighbors.w.showNeighborBand(0);
 assert.equal(neighbors.events('neighbor_band_view').length,0);
 neighbors.w.showNeighborBand(0.01);
 assert.equal(neighbors.w.showNeighborBand,undefined);
 assert.deepEqual(JSON.parse(JSON.stringify(neighbors.events('neighbor_band_view'))),[['event','neighbor_band_view',{}]]);
 neighbors.w.document.addEventListener('click',event=>event.preventDefault());
 for(const position of ['1','2','3']){
  await neighbors.click('.nb-name [data-neighbor-position="'+position+'"]');
  await neighbors.click('.nb-go[data-neighbor-position="'+position+'"]');
 }
 await neighbors.click('.nb-credit a');
 neighbors.w.document.querySelector('.nb-go').dataset.neighborPosition='PRIVATE_CITY';
 await neighbors.click('.nb-go');
 assert.deepEqual(JSON.parse(JSON.stringify(neighbors.events('neighbor_band_click'))),
  ['1','1','2','2','3','3'].map(neighbor_position=>['event','neighbor_band_click',{neighbor_position}]));
 const quick = neighbors.w.document.querySelector('.quickcheck');
 const age = '.quickcheck [data-question="age"][data-answer="0"]';
 assert.equal(quick.hidden,false);
 assert.equal(neighbors.events('quickcheck_use').length,0);
 const stored = JSON.stringify(neighbors.w.localStorage);
 const session = JSON.stringify(neighbors.w.sessionStorage);
 const cookie = neighbors.w.document.cookie;
 const href = neighbors.w.location.href;
 await neighbors.click(age);
 assert.equal(quick.querySelector(age).getAttribute('aria-pressed'),'true');
 assert.ok(neighbors.w.document.querySelector('[data-quickcheck-result]'));
 await neighbors.click('.quickcheck [data-question="license"][data-answer="1"]');
 await neighbors.click('[data-quickcheck-reset]');
 assert.equal(quick.querySelector('[aria-pressed="true"]'),null);
 assert.equal(neighbors.w.document.querySelector('[data-quickcheck-result]'),null);
 await neighbors.click(age);
 assert.equal(neighbors.events('quickcheck_use').length,1);
 assert.deepEqual(Object.keys(neighbors.events('quickcheck_use')[0][2]).sort(),
  ['city_id','memo_available','page_location','page_path','page_referrer','page_title','page_type']);
 assert.equal(JSON.stringify(neighbors.w.localStorage),stored);
 assert.equal(JSON.stringify(neighbors.w.sessionStorage),session);
 assert.equal(neighbors.w.document.cookie,cookie);
 assert.equal(neighbors.w.location.href,href);
 neighbors.dom.window.close();
 for(const [file,opts] of [[cityFile,{local:true}],[cityFile,{disabled:true}],['aomori-menkyo-henno/inakadate.html',{}]]){
  const excluded=await page(file,{neighbors:true,...opts});
  excluded.w.document.addEventListener('click',event=>event.preventDefault());
  await excluded.click('.nb-go');
  await excluded.click(age);
  assert.equal(excluded.w.document.querySelector(age).getAttribute('aria-pressed'),'true');
  assert.equal(excluded.w.showNeighborBand,undefined);
  assert.equal(excluded.w.jkAnalytics,undefined);
  assert.equal(excluded.events().length,0);
  assert.equal(excluded.w.document.querySelector('script[src*="googletagmanager"]'),null);
  excluded.dom.window.close();
 }
 // Every copy implementation is exercised through its real DOM handler, both outcomes.
 const cases=[['hyogo-menkyo-henno/nishinomiya.html','#selection-copy','selected_supports'],['hyogo-gomi-support/kobe.html','[data-gomi-copy]','gomi_consultation'],['outing-plan.html','#outing-copy','outing_plan'],['transport-cost.html','#tc-copy','transport_cost']];
 for(const [file,selector,feature] of cases){
  const h=await page(file,file==='transport-cost.html'?{query:'?pref=hyogo&city=nishinomiya'}:{});
  const memo=h.w.document.querySelector('#selection-memo, #outing-memo');if(memo)memo.value='PRIVATE_MEMO_相談本文';
  await h.click(selector);assert.ok(!JSON.stringify(h.events()).includes('PRIVATE_MEMO'));assert.equal(h.events('memo_copy').length,1,file);assert.equal(h.events('memo_copy')[0][2].feature_type,feature);
  h.deny();await h.click(selector);assert.equal(h.events('memo_copy').length,1,file+' rejected copy');
  if(feature==='gomi_consultation'){h.legacy();await h.click(selector);assert.equal(h.events('memo_copy').length,2,'fallback success once');}
  h.dom.window.close();
 }
 const guide=await page('henno-hanashikata.html');await guide.click('[data-go=quiz]');for(let n=0;n<6;n++)await guide.click('#hk-opts button');await guide.click('.hk-phrase');assert.equal(guide.events('memo_copy').length,1);guide.deny();await guide.click('.hk-phrase');assert.equal(guide.events('memo_copy').length,1);assert.ok(guide.w.document.querySelector('.hk-phrase').textContent.includes('コピーできません'));guide.dom.window.close();
 const family=await page('index.html');await family.click('[data-family-copy]');assert.equal(family.events('memo_copy').length,1);family.deny();await family.click('[data-family-memo]');assert.equal(family.events('memo_copy').length,1);family.legacy();await family.click('[data-family-memo]');assert.equal(family.events('memo_copy').length,2);family.dom.window.close();
 const shared=await page('hyogo-menkyo-henno/nishinomiya.html');
 const trigger=shared.w.document.querySelector('[data-share-city]');assert.ok(trigger);trigger.click();await tick();await shared.click('[data-share-copy]');assert.equal(shared.events('memo_copy').length,1);shared.deny();await shared.click('[data-share-copy]');assert.equal(shared.events('memo_copy').length,1);shared.dom.window.close();
 const t=await page('transport-cost.html',{query:'?pref=hyogo&city=nishinomiya&q=PRIVATE_SEARCH#PRIVATE_HASH'});
 assert.equal(t.events('transport_estimate_view').length,1);assert.equal(t.w.document.querySelector('#tc-estimate').hidden,false);
 for(const value of [1000,3000,2000,1000])await t.click('#tc-fares button[data-value="'+value+'"]');
 await t.click('#tc-trips button[data-value="8"]');assert.equal(t.events('transport_estimate_view').length,1,'re-renders do not count as new use');
 assert.ok(!JSON.stringify(t.events()).includes('PRIVATE_'));t.dom.window.close();
 const unsupported=await page('transport-cost.html',{query:'?pref=okinawa&city=ogimi'});assert.equal(unsupported.events('transport_estimate_view').length,0);assert.equal(unsupported.events('transport_region_view')[0][2].estimate_status,'unsupported');assert.equal(unsupported.w.document.querySelector('#tc-estimate').hidden,true);unsupported.dom.window.close();
 const navigation=await page('transport-cost.html',{query:'?pref=hyogo&city=kobe'});
 const planner=navigation.w.document.querySelector('#tc-emptyOutingLink');
 assert.equal(planner.hidden,false);assert.equal(planner.getAttribute('href'),'outing-plan.html?pref=hyogo&city=kobe');
 assert.ok(navigation.w.document.querySelector('#tc-empty h2').textContent.includes('自動試算に未対応'));
 await navigation.click('#tc-changeRegion');
 await navigation.click('#tc-cities button[data-city="hyogo:akashi"]');await tick();
 assert.equal(navigation.w.document.querySelector('#tc-estimate').hidden,false);
 assert.equal(planner.hidden,true);assert.equal(planner.hasAttribute('href'),false,'old unsupported destination is cleared');
 assert.equal(navigation.events('transport_estimate_view').length,1);
 await navigation.click('#tc-changeRegion');
 await navigation.click('#tc-cities button[data-city="hyogo:kobe"]');await tick();
 assert.equal(navigation.w.document.querySelector('#tc-estimate').hidden,true);
 assert.equal(planner.hidden,false);assert.equal(planner.getAttribute('href'),'outing-plan.html?pref=hyogo&city=kobe');
 assert.equal(navigation.events('transport_estimate_view').length,1,'unsupported selection must not record another result');
 navigation.dom.window.close();
 const invalid=await page('transport-cost.html',{query:'?pref=hyogo&city=DOES_NOT_EXIST'});assert.equal(invalid.events('transport_estimate_view').length,0);assert.equal(invalid.events('transport_region_view').length,0);invalid.dom.window.close();
 const blank=await page('transport-cost.html');assert.equal(blank.events('transport_estimate_view').length,0);blank.dom.window.close();
 const bad=await page('transport-cost.html',{query:'?pref=hyogo&city=nishinomiya',invalidEstimate:true});assert.equal(bad.events('transport_estimate_view').length,0);assert.equal(bad.events('transport_region_view')[0][2].estimate_status,'error');assert.equal(bad.w.document.querySelector('#tc-estimate').hidden,true);bad.dom.window.close();
 const failedCatalog=await page('transport-cost.html',{query:'?pref=hyogo&city=nishinomiya',failCatalog:true});assert.equal(failedCatalog.events('transport_estimate_view').length,0);assert.equal(failedCatalog.events('transport_region_view')[0][2].estimate_status,'error');failedCatalog.dom.window.close();
 const error=await page('transport-cost.html',{failFetch:true});assert.equal(error.events('transport_estimate_view').length,0);error.dom.window.close();
 const local=await page('transport-cost.html',{local:true,query:'?pref=hyogo&city=nishinomiya'});await local.click('#tc-copy');assert.equal(local.events().length,0);assert.equal(local.w.document.querySelectorAll('script[src*="googletagmanager"]').length,0);assert.ok(local.copied().includes('西宮'));local.dom.window.close();
 console.log('PASS: actual page DOM/script integration, copy success/rejection/fallback, result/unsupported/invalid/error, repeated fare updates, local functionality without GA');
})().catch(e=>{console.error(e);process.exit(1)});
