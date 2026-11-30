"""Online booking request (owner, Nov 30): Service -> Day & time -> Details -> Summary.

It is a REQUEST: the office calls to confirm the exact time. No prices (none given).
Saturdays can't be picked (closed). Sends to the form endpoint in scripts/form.json;
the live builds leave the whole section out until that endpoint is set.
"""

SERVICES = [
    ('Gas fireplace inspection', 'Visual check of your gas fireplace', 'flame'),
    ('Wood fireplace inspection', 'Visual check of fireplace &amp; chimney', 'home'),
    ('Chimney sweep', 'Soot &amp; buildup cleaned out', 'wrench'),
    ('Chimney repair', 'Crown, flashing, brick, caps &amp; more', 'shield'),
]
WINDOWS = ['8 AM – 11 AM', '11 AM – 2 PM', '2 PM – 5 PM', '5 PM – 8 PM']


def html():
    svc = ''.join(
        '<button type="button" class="bk-svc" data-v="%s"><span class="bk-ic"><svg class="ico"><use href="#i-%s"/></svg></span>'
        '<span><b>%s</b><small>%s</small></span><svg class="ico bk-go"><use href="#i-arrow"/></svg></button>' % (t, ic, t, d)
        for t, d, ic in SERVICES)
    win = ''.join('<button type="button" class="bk-win" data-v="%s">%s</button>' % (w, w) for w in WINDOWS)
    steps = ''.join('<li%s><i></i><span>%s</span></li>' % (' class="on"' if n == 0 else '', s)
                    for n, s in enumerate(['Service', 'Schedule', 'Details', 'Summary']))
    return '''<section class="sec book" id="book">
<div class="wrap">
<div class="sec-head"><h2>Book Online</h2><p>Pick a service and a time that works for you. We'll call to confirm your appointment.</p></div>
<form class="bk" id="callback" data-endpoint="" novalidate>
<ol class="bk-steps">%s</ol>
<div class="bk-panel is-on" data-step="0"><h3>What do you need?</h3><div class="bk-svcs">%s</div></div>
<div class="bk-panel" data-step="1"><h3>When works best for you?</h3>
<div class="bk-cal"><div class="bk-cal-h"><b class="bk-month"></b><span><button type="button" class="bk-nav bk-prev" aria-label="Earlier days">&#8249;</button><button type="button" class="bk-nav bk-next" aria-label="Later days">&#8250;</button></span></div>
<div class="bk-days"></div><p class="bk-small">Closed Saturdays. Pick your preferred time, and we'll call to confirm the exact time.</p>
<h4>Preferred time</h4><div class="bk-wins">%s</div></div>
<div class="bk-nav-row"><button type="button" class="bk-back">Back</button><button type="button" class="btn bk-next-step" disabled>Continue</button></div></div>
<div class="bk-panel" data-step="2"><h3>Your details</h3>
<div class="bk-grid">
<label><span>Name</span><input name="name" autocomplete="name" required></label>
<label><span>Phone</span><input name="phone" type="tel" inputmode="tel" autocomplete="tel" required></label>
<label><span>Email <i>(optional)</i></span><input name="email" type="email" autocomplete="email"></label>
<label><span>Street address</span><input name="address" autocomplete="street-address" required></label>
<label><span>City</span><input name="city" autocomplete="address-level2" required></label>
<label><span>ZIP code</span><input name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="5" required></label>
<label class="bk-wide"><span>Anything we should know? <i>(optional)</i></span><textarea name="message" rows="3"></textarea></label>
</div>
<input class="cb-hp" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="bk-err" role="alert" hidden></p>
<div class="bk-nav-row"><button type="button" class="bk-back">Back</button><button type="button" class="btn bk-next-step">Continue</button></div></div>
<div class="bk-panel" data-step="3"><h3>Check your request</h3><dl class="bk-sum"></dl>
<p class="bk-err" role="alert" hidden></p>
<div class="bk-nav-row"><button type="button" class="bk-back">Back</button><button type="submit" class="btn bk-send">Request Appointment</button></div></div>
<div class="bk-done" hidden><span class="bk-check">&#10003;</span><h3>Request received</h3><p class="bk-done-p"></p></div>
</form>
</div>
</section>
''' % (steps, svc, win)


CSS = '''
/* online booking */
.book{background:var(--cream)}
.bk{max-width:760px;margin:0 auto;background:#fff;border:1px solid var(--cream-line);border-radius:18px;padding:26px 26px 28px;box-shadow:0 26px 50px -34px rgba(29,49,87,.45);scroll-margin-top:90px}
.bk h3{margin:0 0 16px;font:700 1.3rem/1.2 var(--display);color:var(--navy)}
.bk h4{margin:20px 0 10px;font:700 .95rem/1.2 var(--body);color:var(--navy)}
.bk-steps{list-style:none;margin:0 0 26px;padding:0;display:grid;grid-template-columns:repeat(4,1fr);position:relative}
.bk-steps::before{content:"";position:absolute;left:12.5%;right:12.5%;top:11px;height:2px;background:var(--line)}
.bk-steps li{position:relative;display:grid;justify-items:center;gap:7px;font:600 .8rem/1 var(--body);color:var(--muted)}
.bk-steps i{width:24px;height:24px;border-radius:50%;background:#fff;border:2px solid var(--line);box-sizing:border-box;display:grid;place-items:center;font:700 .7rem/1 var(--body);font-style:normal;color:#fff}
.bk-steps li.on{color:var(--navy)}.bk-steps li.on i{border-color:var(--orange);box-shadow:0 0 0 4px rgba(255,122,28,.18)}
.bk-steps li.done i{background:var(--orange);border-color:var(--orange)}.bk-steps li.done i::after{content:"\\2713"}
.bk-panel{display:none}.bk-panel.is-on{display:block;animation:bkin .25s ease}
@keyframes bkin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.bk-panel.is-on{animation:none}}
.bk-svcs{display:grid;gap:12px}
.bk-svc{display:flex;align-items:center;gap:14px;width:100%;text-align:left;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;cursor:pointer;font:inherit;color:var(--text);transition:border-color .15s,box-shadow .15s,transform .15s}
.bk-svc:hover,.bk-svc:focus-visible{border-color:var(--orange);box-shadow:0 10px 24px -16px rgba(29,49,87,.45);outline:none}
.bk-svc.sel{border-color:var(--orange);background:#fff8f2}
.bk-svc b{display:block;font:700 1.05rem/1.25 var(--display);color:var(--navy)}
.bk-svc small{display:block;margin-top:2px;font-size:.88rem;color:var(--muted)}
.bk-svc>span:nth-child(2){flex:1}
.bk-ic{width:42px;height:42px;flex:none;border-radius:12px;background:#fff1e6;color:var(--orange);display:grid;place-items:center}.bk-ic .ico{width:22px;height:22px}
.bk-go{width:18px;height:18px;color:var(--orange);flex:none}
.bk-cal{border:1px solid var(--line);border-radius:14px;padding:16px}
.bk-cal-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.bk-cal-h b{font:700 1rem/1.2 var(--body);color:var(--navy)}
.bk-cal-h span{display:flex;flex:none;gap:6px}.bk-cal-h .bk-nav{margin:0}
.bk-nav{width:34px;height:34px;border-radius:9px;border:1px solid var(--line);background:#fff;color:var(--navy);font:700 1.2rem/1 var(--body);cursor:pointer;margin-left:6px}
.bk-nav[disabled]{opacity:.35;cursor:default}
.bk-days{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}
.bk-day{border:1px solid transparent;background:#f7f8fa;border-radius:10px;padding:9px 0;cursor:pointer;font:inherit;color:var(--navy);display:grid;gap:3px;justify-items:center}
.bk-day small{font:600 .72rem/1 var(--body);color:var(--muted);text-transform:uppercase;letter-spacing:.04em}
.bk-day b{font:700 1.05rem/1 var(--body)}
.bk-day:hover{border-color:var(--orange)}
.bk-day.sel{background:var(--navy);color:#fff}.bk-day.sel small{color:#c9d2e3}
.bk-day[disabled]{background:transparent;color:#c3c8d2;cursor:default;border-color:transparent}.bk-day[disabled] small{color:#c3c8d2}
.bk-small{margin:12px 0 0;font-size:.8rem;color:var(--muted)}
.bk-wins{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}
.bk-win{border:1px solid var(--line);background:#fff;border-radius:10px;padding:12px 8px;cursor:pointer;font:600 .92rem/1 var(--body);color:var(--navy)}
.bk-win:hover{border-color:var(--orange)}.bk-win.sel{background:var(--navy);border-color:var(--navy);color:#fff}
.bk-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px}
.bk-grid label{display:grid;gap:6px;font:600 .85rem/1.2 var(--body);color:var(--navy)}
.bk-grid label i{font-style:normal;font-weight:400;color:var(--muted)}
.bk-wide{grid-column:1/-1}
.bk input,.bk textarea{font:400 1rem/1.3 var(--body);color:var(--navy);background:#fff;border:1px solid #cfd5df;border-radius:10px;padding:12px;width:100%;box-sizing:border-box}
.bk input:focus,.bk textarea:focus{outline:2px solid var(--orange);outline-offset:1px;border-color:transparent}
.bk textarea{resize:vertical}
.bk .cb-hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
.bk-nav-row{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:20px}
.bk-back{background:none;border:0;color:var(--muted);font:600 .95rem/1 var(--body);cursor:pointer;padding:12px 4px}
.bk .btn.bk-next-step,.bk .btn.bk-send{background:var(--orange);color:#fff;border:0;border-radius:11px;padding:14px 26px;font:700 1rem/1 var(--body);cursor:pointer;justify-content:center}
.bk .btn[disabled]{opacity:.45;cursor:default}
.bk-sum{margin:0;display:grid;grid-template-columns:auto 1fr;gap:10px 18px;font-size:.98rem;border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.bk-sum dt{color:var(--muted);font-weight:600}.bk-sum dd{margin:0;color:var(--navy)}
.bk-err{margin:12px 0 0;font:600 .9rem/1.4 var(--body);color:#c0392b}
.bk-done{text-align:center;padding:18px 0 6px}
.bk-check{display:inline-grid;place-items:center;width:56px;height:56px;border-radius:50%;background:#e8f7ee;color:#1f9d55;font:700 1.6rem/1 var(--body);margin-bottom:10px}
.bk-done p{margin:6px auto 0;max-width:44ch;color:var(--text)}
.bk.sent .bk-steps,.bk.sent .bk-panel{display:none}
/* premium look (owner, Nov 30) */
.book{background:radial-gradient(ellipse 55% 60% at 50% 0%,rgba(255,122,28,.2),rgba(255,122,28,0) 70%),linear-gradient(180deg,#14223f 0%,#1d3157 100%)}
.book .sec-head h2{color:#fff}.book .sec-head p{color:#c9d2e3}
.bk{position:relative;overflow:hidden;border:0;border-radius:22px;padding:32px 30px 30px;box-shadow:0 34px 70px -30px rgba(0,0,0,.6)}
.bk::before{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:linear-gradient(90deg,#ff7a1c,#ffb15c)}
.bk h3{font-size:1.45rem}
.bk-svc{padding:18px 18px;border-radius:16px;box-shadow:0 6px 18px -14px rgba(29,49,87,.5)}
.bk-svc:hover,.bk-svc:focus-visible{transform:translateY(-2px);box-shadow:0 16px 30px -18px rgba(255,122,28,.6)}
.bk-ic{width:48px;height:48px;border-radius:14px;background:linear-gradient(135deg,#ff7a1c,#ff9d4a);color:#fff;box-shadow:0 8px 16px -8px rgba(255,122,28,.8)}
.bk-ic .ico{width:24px;height:24px}
.bk-svc b{font-size:1.12rem}
.bk-day.sel{background:var(--orange);color:#fff;box-shadow:0 8px 16px -8px rgba(255,122,28,.8)}.bk-day.sel small{color:#ffe7d4}
.bk-win.sel{background:var(--orange);border-color:var(--orange);color:#fff;box-shadow:0 8px 16px -8px rgba(255,122,28,.8)}
.bk .btn.bk-next-step,.bk .btn.bk-send{box-shadow:0 12px 24px -12px rgba(255,122,28,.9)}
.bk-steps li.on{color:var(--orange)}
.bk-done .bk-check{background:linear-gradient(135deg,#ff7a1c,#ff9d4a);color:#fff}
@media (max-width:640px){
  .bk{padding:20px 16px 22px;border-radius:16px}
  .bk-steps li{font-size:.7rem}
  .bk-days{gap:4px}.bk-day{padding:8px 0}.bk-day b{font-size:.95rem}.bk-day small{font-size:.62rem}
  .bk-grid{grid-template-columns:1fr}
  .bk-nav-row .btn{flex:1}
  /* compact on phones: the whole service step fits one screen (owner, Dec 1) */
  .book .sec-head{margin-bottom:16px}.book .sec-head p{font-size:.92rem}
  .bk{padding:16px 14px 16px}
  .bk-steps{margin-bottom:14px}.bk-steps i{width:20px;height:20px}.bk-steps::before{top:9px}.bk-steps li{gap:5px;font-size:.66rem}
  .bk h3{font-size:1.12rem;margin-bottom:10px}
  .bk-svcs{gap:8px}
  .bk-svc{padding:10px 12px;gap:11px;border-radius:12px}
  .bk-ic{width:36px;height:36px;border-radius:10px}.bk-ic .ico{width:19px;height:19px}
  .bk-svc b{font-size:.98rem}.bk-svc small{font-size:.8rem;margin-top:1px}
  .bk-go{width:15px;height:15px}
}
'''

JS = r'''<script>
(function(){
  var f=document.getElementById('callback');if(!f||!f.classList.contains('bk'))return;
  var st={step:0,service:'',day:null,win:''},panels=f.querySelectorAll('.bk-panel'),dots=f.querySelectorAll('.bk-steps li');
  var MON=['January','February','March','April','May','June','July','August','September','October','November','December'],MS=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],DW=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
  function go(n){st.step=n;[].forEach.call(panels,function(p,i){p.classList.toggle('is-on',i===n);});
    [].forEach.call(dots,function(d,i){d.classList.toggle('on',i===n);d.classList.toggle('done',i<n);});
    if(n===3)summary();var r=f.getBoundingClientRect();if(r.top<0)f.scrollIntoView({behavior:'smooth',block:'start'});}
  function err(p,t){var e=panels[p].querySelector('.bk-err');if(!e)return;e.hidden=!t;e.textContent=t||'';}
  [].forEach.call(f.querySelectorAll('.bk-svc'),function(b){b.addEventListener('click',function(){
    st.service=b.getAttribute('data-v');[].forEach.call(f.querySelectorAll('.bk-svc'),function(x){x.classList.toggle('sel',x===b);});setTimeout(function(){go(1);},150);});});
  var t0=new Date();t0.setHours(0,0,0,0);var first=new Date(t0);first.setDate(first.getDate()+1);var start=new Date(first),MAXD=28;
  function same(a,b){return a&&b&&a.getTime()===b.getTime();}
  function days(){var box=f.querySelector('.bk-days');box.innerHTML='';
    for(var i=0;i<7;i++){var d=new Date(start);d.setDate(d.getDate()+i);var b=document.createElement('button');b.type='button';b.className='bk-day'+(same(d,st.day)?' sel':'');
      var off=d.getDay()===6||d<first||(d-first)/864e5>=MAXD;b.disabled=off;b.innerHTML='<small>'+DW[d.getDay()]+'</small><b>'+d.getDate()+'</b>';
      if(!off)(function(dd){b.addEventListener('click',function(){st.day=dd;days();ready();});})(d);box.appendChild(b);}
    var end=new Date(start);end.setDate(end.getDate()+6);
    f.querySelector('.bk-month').textContent=(end.getMonth()!==start.getMonth()?MS[start.getMonth()]+' – '+MS[end.getMonth()]:MON[start.getMonth()])+' '+end.getFullYear();
    f.querySelector('.bk-prev').disabled=start<=first;f.querySelector('.bk-next').disabled=(start-first)/864e5+7>=MAXD;}
  f.querySelector('.bk-prev').addEventListener('click',function(){start.setDate(start.getDate()-7);if(start<first)start=new Date(first);days();});
  f.querySelector('.bk-next').addEventListener('click',function(){start.setDate(start.getDate()+7);days();});
  [].forEach.call(f.querySelectorAll('.bk-win'),function(b){b.addEventListener('click',function(){st.win=b.getAttribute('data-v');
    [].forEach.call(f.querySelectorAll('.bk-win'),function(x){x.classList.toggle('sel',x===b);});ready();});});
  function ready(){panels[1].querySelector('.bk-next-step').disabled=!(st.day&&st.win);}
  days();
  if(window.__TITAN_CITY&&!f.elements.city.value)f.elements.city.value=window.__TITAN_CITY.c;
  [].forEach.call(f.querySelectorAll('.bk-back'),function(b){b.addEventListener('click',function(){go(Math.max(0,st.step-1));});});
  panels[1].querySelector('.bk-next-step').addEventListener('click',function(){if(st.day&&st.win)go(2);});
  function val(n){return f.elements[n].value.trim();}
  f.addEventListener('input',function(){err(2,'');err(3,'');});
  panels[2].querySelector('.bk-next-step').addEventListener('click',function(){
    if(!val('name')){err(2,'Please add your name.');f.elements.name.focus();return;}
    if(val('phone').replace(/\D/g,'').length<10){err(2,'Please add a phone number with area code.');f.elements.phone.focus();return;}
    if(val('email')&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val('email'))){err(2,'Please check your email address.');f.elements.email.focus();return;}
    if(!val('address')){err(2,'Please add your street address.');f.elements.address.focus();return;}
    if(!val('city')){err(2,'Please add your city.');f.elements.city.focus();return;}
    if(!/^\d{5}$/.test(val('zip'))){err(2,'Please add a 5-digit ZIP code.');f.elements.zip.focus();return;}
    err(2,'');go(3);});
  function dayText(){return st.day?DW[st.day.getDay()]+', '+MON[st.day.getMonth()]+' '+st.day.getDate():'';}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function summary(){var rows=[['Service',st.service],['Preferred time',dayText()+', '+st.win],['Name',val('name')],['Phone',val('phone')]];
    if(val('email'))rows.push(['Email',val('email')]);rows.push(['Address',val('address')+', '+val('city')+', WA '+val('zip')]);if(val('message'))rows.push(['Note',val('message')]);
    f.querySelector('.bk-sum').innerHTML=rows.map(function(r){return '<dt>'+r[0]+'</dt><dd>'+esc(r[1])+'</dd>';}).join('');}
  f.addEventListener('submit',function(e){e.preventDefault();if(st.step!==3)return;if(f.elements.company.value)return;
    var ep=f.getAttribute('data-endpoint');if(!ep){err(3,'Preview only: online booking is not connected yet.');return;}
    var d=new FormData();d.append('service',st.service);d.append('preferred_day',dayText());d.append('preferred_time',st.win);
    ['name','phone','email','address','city','zip','message'].forEach(function(n){d.append(n,val(n));});d.append('state','WA');d.append('page',document.title);d.append('_subject','New booking request: '+st.service+' ('+dayText()+', '+st.win+')');d.append('_template','table');d.append('_captcha','false');if(window.__TITAN_CITY)d.append('ad_city',window.__TITAN_CITY.c);
    var b=f.querySelector('.bk-send');b.disabled=true;b.textContent='Sending...';
    fetch(ep,{method:'POST',headers:{'Accept':'application/json'},body:d}).then(function(r){return r.json().catch(function(){return {};}).then(function(j){if(!r.ok||j.success===false||j.success==='false')throw 0;
      f.classList.add('sent');var dn=f.querySelector('.bk-done');dn.hidden=false;
      dn.querySelector('.bk-done-p').textContent='Thanks, '+val('name')+'. We got your request for '+st.service.toLowerCase()+' on '+dayText()+', '+st.win+'. We will call you at '+val('phone')+' to confirm your appointment.';
    });}).catch(function(){b.disabled=false;b.textContent='Request Appointment';err(3,'That did not go through. Please call (425) 493-4140.');});});
})();
</script>
'''
