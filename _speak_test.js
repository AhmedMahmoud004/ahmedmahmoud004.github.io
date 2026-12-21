const fs = require('fs');
const { JSDOM } = require('jsdom');
const speak = fs.readFileSync('assets/speak.js', 'utf8');
const html = fs.readFileSync('ar/about.html', 'utf8');
function makeDom(opts = {}) {
  const dom = new JSDOM(html, { runScripts: 'outside-only', url: 'https://example.test/ar/about' });
  const w = dom.window;
  if (opts.web !== false) {
    const fake = { spoken: [], paused:false, cancelled:0,
      speak(u){ this.spoken.push(u.text); w.__lastU=u; }, cancel(){ this.cancelled++; this.paused=false; },
      pause(){ this.paused=true; }, resume(){ this.paused=false; },
      getVoices(){ return [{name:'Arabic Egypt',lang:'ar-EG'}]; }, addEventListener(){} };
    w.speechSynthesis = fake;
    w.SpeechSynthesisUtterance = function(t){ this.text=t; };
  }
  if (opts.bridge) {
    w.__spoken = [];
    w.EBTTTS = { available: () => true,
      voices: () => JSON.stringify([{name:'ar-x',locale:'ar_EG',label:'Arabic'}]),
      speak: (t,r,v) => { w.__spoken.push([t,r]); w.__pending = true; },
      stop: () => { w.__stopped = true; } };
  }
  w.eval(speak);
  w.document.dispatchEvent(new w.Event('DOMContentLoaded'));
  return w;
}
function ok(n,c,e){ console.log((c?'PASS ':'FAIL ')+n+(e?' :: '+e:'')); if(!c) process.exitCode=1; }

let w = makeDom({web:false, bridge:true});
const d = w.document;
const play = d.getElementById('ebt-play');
ok('bridge play enabled', play.disabled === false);
play.click();
ok('bridge spoke chunk', w.__spoken.length === 1, 'calls='+w.__spoken.length);
const n1 = w.__spoken.length;
w.__ebtTtsEvent('done');
ok('bridge done advances', w.__spoken.length === n1+1, 'calls='+w.__spoken.length);
// pause with native
d.getElementById('ebt-pause').click();
ok('native pause stops engine', w.__stopped === true);
ok('native pause status', d.getElementById('ebt-status').textContent === 'القراءة متوقفة مؤقتًا', d.getElementById('ebt-status').textContent);
const beforeResume = w.__spoken.length;
d.getElementById('ebt-resume').click();
ok('native resume re-speaks current chunk', w.__spoken.length === beforeResume+1, 'calls='+w.__spoken.length);
ok('resume status', d.getElementById('ebt-status').textContent === 'استكمال القراءة');
// done events after stop are ignored
d.getElementById('ebt-stop').click();
const afterStop = w.__spoken.length;
w.__ebtTtsEvent('done');
ok('no advance after stop', w.__spoken.length === afterStop, 'calls='+w.__spoken.length);
// web path still fine
let w2 = makeDom();
w2.document.getElementById('ebt-play').click();
ok('web speak works', w2.speechSynthesis.spoken.length === 1);
