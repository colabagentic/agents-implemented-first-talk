# The page

This is the whole page. Copy everything inside the code block below into a new file named `first-talk.html`, and change only these three spots:

- `PLAN_TITLE_HERE` is in two places. Put the plan's `title` there. Write `&` as `&amp;` and `<` as `&lt;`.
- `PLAN_JSON_HERE` is in one place. Put the whole finished plan there, as JSON. Write every `<` inside it as `\u003c`.

Leave every other line as it is. The clock, the tick boxes and the notes depend on them.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>PLAN_TITLE_HERE</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{color-scheme:light dark;--band:#141414;--red:light-dark(#b0301f,#f08a75);--gold:#f6d58a;--bg:light-dark(#faf7f0,#1d1b18);--soft:light-dark(#f1ece0,#282520);--ink:light-dark(#141414,#f5f0e6);--mute:light-dark(#5d574b,#bfb7a6);--line:light-dark(#d5cdbb,#454037);--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;--sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 var(--sans)}
.band{padding:clamp(28px,4vw,52px) max(5vw,16px)}
.in{max-width:1120px;margin:auto}
.dark{background:var(--band);color:#faf7f0}
.soft{background:var(--soft)}
h1,h2{font-family:var(--serif);font-weight:600;line-height:1.1;margin:0;text-wrap:balance}
h1{font-size:clamp(34px,6vw,54px)}
h2{font-size:clamp(25px,3.6vw,34px)}
p{margin:0}
.lead{font-size:18px;margin-top:10px;max-width:60ch}
.fields,.btns{display:flex;flex-wrap:wrap;gap:12px 20px;margin-top:22px;align-items:center}
.fields label{flex:1 1 200px;max-width:320px;font-size:14px}
.fields input{display:block;width:100%;min-height:44px;margin-top:4px;padding:8px 12px;border:0;border-radius:6px;background:#fff;color:#141414;font:600 16px var(--sans)}
.clock{display:flex;flex-wrap:wrap;gap:12px 44px;margin-top:24px}
.clock span{font-size:14px;color:#d9d2c3}
.clock b{display:block;font:600 clamp(24px,4vw,34px)/1.15 var(--serif);font-variant-numeric:tabular-nums}
.btn{min-height:44px;padding:11px 18px;border:2px solid #faf7f0;border-radius:6px;background:transparent;color:#faf7f0;font:600 16px/1.2 var(--sans);text-decoration:none;cursor:pointer}
.btn.main{background:var(--gold);border-color:var(--gold);color:#141414}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
main :focus-visible{outline-color:var(--red)}
.path{list-style:none;display:grid;gap:4px;margin:30px 0 0;padding:0}
.path a{display:block;height:100%;padding:10px 10px 12px;border-top:5px solid #6d675c;color:inherit;text-decoration:none}
.path a:hover{background:#ffffff14}
.path strong{display:block;font:600 18px/1.25 var(--serif)}
.path small{display:block;font-size:14px;color:#d9d2c3}
.path .now a{border-color:var(--gold);background:var(--gold);color:#141414}
.path .now small{color:#141414}
.path .done a{border-color:var(--gold)}
.step{margin-top:44px;padding-top:28px;border-top:1px solid var(--line)}
.step:first-child{margin-top:0;padding-top:0;border:0}
.head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:4px 20px}
.head span{color:var(--mute);font-weight:600}
.goal{margin:6px 0 14px;color:var(--mute)}
.q{display:grid;grid-template-columns:40px minmax(0,1.15fr) minmax(0,1fr);gap:6px 16px;padding:18px 0;border-top:1px solid var(--line)}
.q input{width:26px;height:26px;margin:2px 0 0;accent-color:#b0301f}
.ask{display:block;font-size:20px;line-height:1.35;font-weight:600;cursor:pointer}
.q:has(input:checked) .ask{opacity:.55;text-decoration:line-through;text-decoration-thickness:1px}
.extra{font-size:14px;font-weight:600;color:var(--red)}
.more{margin:10px 0 0;padding-left:22px}
.more li{padding:3px 0}
.why p+p{margin-top:8px;color:var(--mute)}
.fill{border-bottom:2px dotted currentColor}
.notes{display:block;margin-top:8px;font-weight:600}
textarea{display:block;width:100%;min-height:80px;margin-top:6px;padding:10px 12px;border:1.5px solid var(--line);border-radius:6px;background:light-dark(#fff,#141311);color:var(--ink);font:16px/1.45 var(--sans);resize:vertical}
dl{margin:16px 0 0}
dl div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.8fr);gap:4px 24px;padding:14px 0;border-top:1px solid var(--line)}
dt{font-weight:700}
dd{margin:0}
@media(max-width:720px){.path{grid-template-columns:1fr!important}.path a{display:flex;align-items:baseline;gap:10px;padding:9px 10px;border-top:0;border-left:5px solid #6d675c}.path strong{flex:1}}
@media(max-width:640px){.q{grid-template-columns:36px minmax(0,1fr)}.why{grid-column:2;margin-top:8px}dl div{grid-template-columns:minmax(0,1fr)}}
@media print{.dark{background:none;color:#000}.btns,.clock,.fields{display:none}.path small,.path strong{color:#000}.q,.step{break-inside:avoid}}
</style>
</head>
<body>
<header class="band dark"><div class="in">
<h1>PLAN_TITLE_HERE</h1>
<p class="lead" id="lead"></p>
<div class="fields">
<label>Their first name<input id="f-name" autocomplete="off"></label>
<label>Their business or group<input id="f-org" autocomplete="off"></label>
</div>
<div class="clock"><p><span>Now</span><b id="now"></b></p><p><span>Time</span><b id="left"></b></p></div>
<div class="btns"><a class="btn main" id="join" target="_blank" rel="noopener noreferrer" hidden>Join the call</a><button class="btn" id="go" type="button">Start the clock</button></div>
<p class="lead" id="unsaved" role="status" hidden>This browser is not saving your notes. Copy them before you close this page.</p>
<ol class="path" id="path"></ol>
</div></header>
<main class="band"><div class="in" id="steps"></div></main>
<section class="band soft"><div class="in"><h2>If this happens</h2><dl id="ifs"></dl></div></section>
<footer class="band dark"><div class="in">
<h2>When you hang up</h2>
<p class="lead" id="after"></p>
<div class="btns"><button class="btn main" id="copy" type="button">Copy my notes</button><button class="btn" id="clear" type="button">Clear this page</button><span id="msg" role="status"></span></div>
<textarea id="out" aria-label="Your notes to copy" readonly hidden></textarea>
</div></footer>
<script type="application/json" id="plan">PLAN_JSON_HERE</script>
<script>
(() => {
const $ = id => document.getElementById(id);
const P = JSON.parse($('plan').textContent);
P.minutes = P.steps.reduce((n, s) => n + s.min, 0);
const BLANK = {name: '___', org: 'your group'};
const START = P.start ? Date.parse(P.start) : 0;
const LENGTH = P.minutes * 60000;
const KEY = 'first-talk:' + (P.id || P.title + (P.start || ''));
const empty = () => ({asked: {}, notes: {}, name: P.name || '', org: P.org || '', began: 0});
let state = empty();

// Notes stay in this browser. Nothing on this page is sent anywhere.
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { $('unsaved').hidden = false; } };
try { state = Object.assign(state, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch (e) {}

const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const value = f => f === 'minutes' ? P.minutes : (state[f] || BLANK[f]);
const rich = s => esc(s).replace(/\{(name|org|minutes)\}/g, '<span class="fill" data-f="$1"></span>');
const plain = s => String(s).replace(/\{(name|org|minutes)\}/g, (m, f) => value(f));
const list = (tag, title, items) => items && items.length ? `<p class="goal" style="margin:10px 0 0">${title}</p><${tag} class="more" style="margin-top:2px">${items.map(x => `<li>${rich(x)}</li>`).join('')}</${tag}>` : '';

let at = 0;
P.steps.forEach((s, i) => { s.id = 'step-' + (i + 1); s.from = at; at += s.min; });
const when = m => START ? new Date(START + m * 60000).toLocaleTimeString([], {hour: 'numeric', minute: '2-digit'}) : (m ? m + ' min in' : 'Start');

$('lead').innerHTML = rich(P.lead);
$('after').innerHTML = rich(P.after);
if (/^https:\/\//.test(P.join || '')) { $('join').href = P.join; $('join').hidden = false; } else $('go').classList.add('main');
if (START) $('go').textContent = 'We started late, start now';
$('path').style.gridTemplateColumns = P.steps.map(s => `minmax(104px,${s.min}fr)`).join(' ');
$('path').innerHTML = P.steps.map(s => `<li id="p-${s.id}"><a href="#${s.id}"><small>${when(s.from)}</small><strong>${esc(s.name)}</strong><small>${s.min} min</small></a></li>`).join('');
$('steps').innerHTML = P.steps.map(s => `<section class="step" id="${s.id}"><div class="head"><h2>${esc(s.name)}</h2><span>${s.min} min</span></div><p class="goal">${rich(s.goal)}</p>${s.questions.map((q, i) => {
  const id = s.id + '-q' + i;
  return `<div class="q"><input type="checkbox" id="${id}"><div><label class="ask" for="${id}">${rich(q.ask)}</label>${q.must ? '' : '<span class="extra">If time is left</span>'}${list('ol', 'Ask each one', q.each)}${list('ul', 'Then ask', q.then)}</div><div class="why"><p><b>Why:</b> ${rich(q.why)}</p><p><b>Listen for:</b> ${rich(q.listen)}</p></div></div>`;
}).join('')}<label class="notes">What they said<textarea id="n-${s.id}" placeholder="Names, dates, numbers"></textarea></label></section>`).join('');
$('ifs').innerHTML = P.ifs.map(r => `<div><dt>${rich(r[0])}</dt><dd>${rich(r[1])}</dd></div>`).join('');

const fill = () => document.querySelectorAll('.fill').forEach(e => { e.textContent = value(e.dataset.f); });
const paint = () => {
  document.querySelectorAll('.q input').forEach(b => { b.checked = !!state.asked[b.id]; });
  document.querySelectorAll('.step textarea').forEach(a => { a.value = state.notes[a.id] || ''; });
  $('f-name').value = state.name;
  $('f-org').value = state.org;
  fill();
};
$('steps').addEventListener('input', e => {
  if (e.target.type === 'checkbox') state.asked[e.target.id] = e.target.checked;
  else state.notes[e.target.id] = e.target.value;
  save();
});
for (const f of ['name', 'org']) $('f-' + f).addEventListener('input', e => { state[f] = e.target.value; save(); fill(); });

const span = m => m >= 2880 ? Math.round(m / 1440) + ' days' : m >= 60 ? Math.floor(m / 60) + ' h ' + m % 60 + ' min' : m + ' min';
const tick = () => {
  const t = Date.now(), began = state.began || START, gone = (t - began) / 60000;
  const live = began && t >= began && t < began + LENGTH;
  const now = live ? P.steps.filter(s => gone >= s.from).pop() : null;
  if (!began || t < began) {
    $('now').textContent = began ? 'Starts in ' + span(Math.ceil((began - t) / 60000)) : 'Ready when you are';
    $('left').textContent = P.minutes + ' min to talk';
  } else {
    $('now').textContent = live ? now.name : 'Time is up';
    $('left').textContent = live ? span(Math.ceil(P.minutes - gone)) + ' left' : 'Pick the next day';
  }
  P.steps.forEach(s => {
    const c = $('p-' + s.id).classList;
    c.toggle('now', s === now);
    c.toggle('done', !!began && t >= began && s !== now && gone >= s.from + s.min);
  });
};
$('go').onclick = () => { state.began = Date.now(); save(); tick(); };

$('copy').onclick = async () => {
  const text = [
    'Notes from: ' + P.title,
    'Date: ' + new Date(state.began || START || Date.now()).toLocaleDateString('en-US', {dateStyle: 'medium'}),
    'Name: ' + (state.name || 'not filled in'),
    'Business or group: ' + (state.org || 'not filled in'),
    ...P.steps.map(s => '\n' + s.name + '\n' + s.questions.map((q, i) => (state.asked[s.id + '-q' + i] ? '[asked] ' : '[not asked] ') + plain(q.ask)).join('\n') + '\nNotes: ' + (state.notes['n-' + s.id] || 'none'))
  ].join('\n');
  try {
    await navigator.clipboard.writeText(text);
    $('msg').textContent = 'Copied. Paste it into the chat.';
  } catch (e) {
    $('out').hidden = false; $('out').value = text; $('out').select();
    $('msg').textContent = 'Copy the text below.';
  }
};
let sure = 0;
$('clear').onclick = () => {
  if (!sure) {
    sure = setTimeout(() => { sure = 0; $('clear').textContent = 'Clear this page'; }, 4000);
    $('clear').textContent = 'Tap again to clear';
    return;
  }
  clearTimeout(sure); sure = 0; $('clear').textContent = 'Clear this page';
  state = empty(); save(); paint(); tick();
  $('out').hidden = true; $('msg').textContent = 'Cleared.';
};
paint(); tick(); setInterval(tick, 1000);
})();
</script>
</body>
</html>
```
