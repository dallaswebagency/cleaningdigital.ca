/* CleaningDigital pricing: "Build your plan" cart + inquiry form (pricing.html only) */
(function(){
  /* MAILER: Google Apps Script web app URL (see _email/README.md). Runs as nakul@cleanningdigital.com, deployed Dec 4 2026. */
  var MAILER='https://script.google.com/macros/s/AKfycbyb5kPnoFctjt7vnlnfkiqhSF4Z7bEmY3hO4IGvKztkG7nRdYSHAt45zwbaLgfIcm1vxQ/exec';
  var FORM_TO='https://formsubmit.co/ajax/karen@cleaningdigital.ca', FORM_CC='nakul@dallaswebagency.us', THANKS='thank-you';
  var KEY='cdPlan';
  /* g: group (only one item per group), once: one-time price, mo: monthly price, q: quantity allowed, por: price on request */
  var C={
    'launch':{n:'Combo: Business Launch',g:'combo',once:799,mo:225,d:'5-page website and setup plus Starter Care Plan'},
    'web-starter':{n:'Starter Website',g:'website',once:799,d:'Up to 5 pages, hosting for year one'},
    'web-business':{n:'Business Website',g:'website',once:1299,d:'Up to 8 pages, Google Business Profile setup'},
    'web-premium':{n:'Premium Website & Branding',g:'website',once:1899,d:'Up to 12 pages, full logo and brand'},
    'mk-local':{n:'Local Visibility',g:'marketing',mo:499,d:'Local SEO and Google Business Profile'},
    'mk-growth':{n:'Lead Generation Growth',g:'marketing',mo:899,d:'Local SEO plus Google Ads management'},
    'mk-complete':{n:'Complete Digital Growth',g:'marketing',mo:1299,d:'Advanced SEO, Ads, CRO and strategy calls'},
    'combo-launch':{n:'Combo: Launch & Visibility',g:'combo',once:1299,mo:499,d:'Business website plus Local Visibility'},
    'combo-growth':{n:'Combo: Website & Lead Growth',g:'combo',once:1899,mo:899,d:'Premium website plus Lead Generation Growth'},
    'combo-complete':{n:'Combo: Complete Business Growth',g:'combo',once:2499,mo:1299,d:'Premium custom website plus complete marketing'},
    'ads-lp':{n:'Google Ads landing page',once:299,d:'One page built for your ads, with a quote form',isNew:1},
    'logo':{n:'Logo design & branding',once:399},
    'gbp-setup':{n:'Google Business Profile setup',once:149},
    'gads-setup':{n:'Google Ads campaign setup',once:249},
    'extra-page':{n:'Additional website page',once:100,q:1,unit:'page'},
    'location-page':{n:'Additional location landing page',once:199,q:1,unit:'page'},
    'maintenance':{n:'Website maintenance',mo:79},
    'dev-hours':{n:'Additional website development',once:50,q:1,unit:'hour'},
    'booking-setup':{n:'Booking system setup',por:1},
    'meta-setup':{n:'Meta ads setup',por:1},
    'geo-setup':{n:'GEO / AI search setup',por:1},
    'ai-standard':{n:'AI receptionist: Standard (chat and messaging)',g:'ai',por:1},
    'ai-pro':{n:'AI receptionist: Professional (adds texting and missed calls)',g:'ai',por:1},
    'ai-premium':{n:'AI receptionist: Premium (adds AI phone answering)',g:'ai',por:1}
  };
  var SUGGEST=['ads-lp','gbp-setup','location-page','ai-pro','logo','maintenance'];
  var cart=load();
  function load(){try{var x=JSON.parse(localStorage.getItem(KEY)||'[]');return x.filter(function(i){return C[i.id]})}catch(e){return []}}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(cart))}catch(e){}}
  function ev(n,p){try{if(window.gtag)window.gtag('event',n,p||{})}catch(e){}}
  function money(v){return '$'+v.toLocaleString('en-CA')}
  function has(id){return cart.some(function(i){return i.id===id})}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function price(it){var c=C[it.id];if(c.por)return 'Quoted after call';var p=[];if(c.once)p.push(money(c.once*(it.q||1))+' one-time');if(c.mo)p.push(money(c.mo)+'/month');return p.join(' + ')}
  function totals(){var o=0,m=0,por=0;cart.forEach(function(it){var c=C[it.id];if(c.por){por++;return}o+=(c.once||0)*(it.q||1);m+=(c.mo||0)});return {o:o,m:m,por:por}}

  function add(id){
    var c=C[id], msg='';
    if(has(id)&&!c.q){openDrawer();return}
    if(c.q&&has(id)){cart.forEach(function(i){if(i.id===id)i.q=(i.q||1)+1});}
    else{
      var drop=[];
      cart=cart.filter(function(i){var g=C[i.id].g;
        var clash=(c.g&&g===c.g)||(c.g==='combo'&&(g==='website'||g==='marketing'))||((c.g==='website'||c.g==='marketing')&&g==='combo');
        if(clash)drop.push(C[i.id].n);return !clash});
      cart.push({id:id,q:1});
      if(drop.length)msg='Replaced '+drop.join(' and ')+' with '+c.n+'.';
    }
    save();render();toast(msg||(c.n+' added to your plan.'));
    ev('add_to_cart',{currency:'CAD',value:c.once||c.mo||0,items:[{item_id:id,item_name:c.n}]});
  }
  function remove(id){cart=cart.filter(function(i){return i.id!==id});save();render();}
  function qty(id,d){cart.forEach(function(i){if(i.id===id)i.q=Math.max(1,(i.q||1)+d)});save();render();}

  /* sticky bar */
  var bar=document.createElement('div');bar.className='pc-bar';bar.setAttribute('aria-live','polite');
  bar.innerHTML='<span class="pc-bar-ic" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6h15l-1.5 9h-12z"/><path d="M6 6 5 3H2"/><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/></svg><i class="pc-count">0</i></span><span class="pc-bar-t"></span><button type="button" class="btn btn-primary pc-bar-btn">Review my plan</button>';
  document.body.appendChild(bar);
  bar.querySelector('.pc-bar-btn').addEventListener('click',openDrawer);

  /* drawer */
  var dr=document.createElement('div');dr.className='pc-drawer';dr.setAttribute('role','dialog');dr.setAttribute('aria-modal','true');dr.setAttribute('aria-label','Your plan');dr.hidden=true;
  dr.innerHTML='<div class="pc-scrim" data-close></div><div class="pc-panel"><div class="pc-head"><div><span class="pc-k">Build your plan</span><h2>Your plan</h2></div><button type="button" class="pc-x" data-close aria-label="Close">&times;</button></div><div class="pc-body"><div class="pc-items"></div><div class="pc-totals"></div><div class="pc-sugg"></div><form class="pc-form" novalidate><h3>Send us your plan</h3><p class="pc-note">We will review it and get back to you with next steps. No payment is taken here.</p><div class="pc-grid"><label>Name<span>*</span><input name="Name" autocomplete="name" required></label><label>Email<span>*</span><input name="email" type="email" autocomplete="email" required></label><label>Phone number<span>*</span><input name="Phone" type="tel" autocomplete="tel" required></label><label>Website<input name="Website" type="text" inputmode="url" placeholder="yourcompany.ca (optional)"></label></div><label>Anything we should know?<textarea name="Message" rows="3" placeholder="Services, service areas, timing (optional)"></textarea></label><input type="text" name="_honey" class="pc-hp" tabindex="-1" autocomplete="off" aria-hidden="true"><p class="pc-err" role="alert"></p><button type="submit" class="btn btn-primary btn-pill pc-send">Send my plan</button></form><div class="pc-done" hidden></div></div></div>';
  document.body.appendChild(dr);
  dr.addEventListener('click',function(e){
    var t=e.target;
    if(t.closest('[data-close]')){closeDrawer();return}
    var b=t.closest('[data-act]');if(!b)return;
    var id=b.getAttribute('data-id'),a=b.getAttribute('data-act');
    if(a==='rm')remove(id);else if(a==='plus')qty(id,1);else if(a==='minus')qty(id,-1);else if(a==='add')add(id);
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!dr.hidden)closeDrawer()});
  var lastFocus=null;
  function openDrawer(){if(tEl)tEl.classList.remove('show');lastFocus=document.activeElement;dr.hidden=false;document.documentElement.classList.add('pc-lock');requestAnimationFrame(function(){dr.classList.add('open')});var x=dr.querySelector('.pc-x');x&&x.focus();ev('view_cart',{currency:'CAD',value:totals().o});}
  function closeDrawer(){dr.classList.remove('open');document.documentElement.classList.remove('pc-lock');setTimeout(function(){dr.hidden=true},300);if(lastFocus&&lastFocus.focus)lastFocus.focus();}

  var tEl=null,tT=null;
  function toast(m){if(!tEl){tEl=document.createElement('div');tEl.className='pc-toast';tEl.setAttribute('role','status');document.body.appendChild(tEl)}tEl.textContent=m;tEl.classList.add('show');clearTimeout(tT);tT=setTimeout(function(){tEl.classList.remove('show')},2600)}

  function render(){
    var n=cart.reduce(function(s,i){return s+1},0), T=totals();
    bar.classList.toggle('show',n>0);
    bar.querySelector('.pc-count').textContent=n;
    var parts=[];if(T.o)parts.push(money(T.o)+' one-time');if(T.m)parts.push(money(T.m)+'/month');if(T.por)parts.push(T.por+' quoted after call');
    bar.querySelector('.pc-bar-t').innerHTML='<b>'+n+' item'+(n===1?'':'s')+'</b> '+esc(parts.join(' + '));
    /* buttons on the page */
    [].forEach.call(document.querySelectorAll('[data-add]'),function(b){var id=b.getAttribute('data-add'),on=has(id)&&!C[id].q;b.classList.toggle('is-added',on);b.setAttribute('aria-pressed',on?'true':'false');var l=b.querySelector('.pc-l');if(l)l.textContent=on?(b.getAttribute('data-on')||'Added to plan'):(b.getAttribute('data-off')||'Add to my plan')});
    /* items */
    var box=dr.querySelector('.pc-items');
    if(!n){box.innerHTML='<div class="pc-empty"><b>Your plan is empty.</b><span>Add a website, a monthly plan or a combo, then any extras you need.</span><button type="button" class="btn btn-ghost" data-close>Browse packages</button></div>';}
    else{
      var groups=[['One-time',function(c){return c.once&&!c.mo&&!c.por}],['Monthly',function(c){return c.mo&&!c.once}],['Website + monthly',function(c){return c.once&&c.mo}],['Quoted after call',function(c){return c.por}]];
      box.innerHTML=groups.map(function(g){var its=cart.filter(function(i){return g[1](C[i.id])});if(!its.length)return '';
        return '<div class="pc-grp"><span class="pc-gt">'+g[0]+'</span>'+its.map(function(it){var c=C[it.id];
          var q=c.q?'<span class="pc-q"><button type="button" data-act="minus" data-id="'+it.id+'" aria-label="One less '+esc(c.unit||'')+'">&minus;</button><b>'+it.q+'</b><button type="button" data-act="plus" data-id="'+it.id+'" aria-label="One more '+esc(c.unit||'')+'">+</button><small>'+esc(c.unit)+(it.q>1?'s':'')+'</small></span>':'';
          return '<div class="pc-it"><div class="pc-it-t"><b>'+esc(c.n)+'</b>'+(c.d?'<small>'+esc(c.d)+'</small>':'')+q+'</div><div class="pc-it-p">'+esc(price(it))+'</div><button type="button" class="pc-rm" data-act="rm" data-id="'+it.id+'" aria-label="Remove '+esc(c.n)+'">&times;</button></div>'}).join('')+'</div>'}).join('');
    }
    var tot=dr.querySelector('.pc-totals');
    tot.innerHTML=n?('<div><span>One-time total</span><b>'+money(T.o)+'</b></div><div><span>Monthly total</span><b>'+money(T.m)+'/month</b></div><div class="pc-first"><span>First payment</span><b>'+money(T.o+T.m)+'</b></div>'+(T.por?'<p>'+T.por+' item'+(T.por>1?'s are':' is')+' quoted after a short call and not included above.</p>':'')+'<p>Prices in CAD, before tax. Google Ads budget is paid directly to Google.</p>'):'';
    var sg=SUGGEST.filter(function(id){return !has(id)}).slice(0,4);
    dr.querySelector('.pc-sugg').innerHTML=(n&&sg.length)?('<span class="pc-gt">Popular add-ons</span><div class="pc-chips">'+sg.map(function(id){var c=C[id];return '<button type="button" class="pc-chip" data-act="add" data-id="'+id+'">+ '+esc(c.n.replace(/ \(.*\)/,''))+' <small>'+(c.por?'quote':esc(c.once?money(c.once):money(c.mo)+'/mo'))+'</small></button>'}).join('')+'</div>'):'';
    dr.querySelector('.pc-form').style.display=n?'':'none';
  }

  function summary(){return cart.map(function(it){var c=C[it.id];return '- '+c.n+(c.q?' x'+it.q:'')+': '+price(it)}).join('\n')}

  var form=dr.querySelector('.pc-form');
  form.addEventListener('submit',function(e){
    e.preventDefault();
    var f=form.elements, err=form.querySelector('.pc-err');err.textContent='';
    var name=f['Name'].value.trim(),email=f['email'].value.trim(),phone=f['Phone'].value.trim();
    if(!name||!email||!phone){err.textContent='Please add your name, email and phone number.';return}
    if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){err.textContent='Please check your email address.';return}
    if(f['_honey'].value)return;
    if(!cart.length){err.textContent='Add at least one package or service first.';return}
    var T=totals(), btn=form.querySelector('.pc-send'); btn.disabled=true; btn.textContent='Sending...';
    var website=f['Website'].value.trim(), message=f['Message'].value.trim();
    var items=cart.map(function(it){var c=C[it.id];return {name:c.n,qty:it.q||1,price:price(it),type:c.por?'quote':(c.once&&c.mo?'both':(c.mo?'monthly':'one-time'))}});
    var payload={name:name,email:email,phone:phone,website:website,message:message,items:items,
      oneTime:money(T.o),monthly:money(T.m)+'/month',firstPayment:money(T.o+T.m),quoted:T.por,page:location.href,_honey:''};
    try{sessionStorage.setItem('cdPlanSent',JSON.stringify({name:name,value:T.o+T.m,items:items.map(function(i){return i.name+(i.qty>1?' x'+i.qty:'')+': '+i.price}),
      totals:'One-time '+money(T.o)+' + '+money(T.m)+'/month'+(T.por?' + '+T.por+' quoted after call':'')+' (CAD, before tax)'}))}catch(x){}
    ev('begin_checkout',{currency:'CAD',value:T.o+T.m});
    var req;
    if(MAILER){
      req=fetch(MAILER,{method:'POST',body:JSON.stringify(payload)}).then(function(r){return r.json()}).then(function(j){if(!j||!j.ok)throw new Error((j&&j.error)||'send failed')});
    }else{
      var fd={_subject:'New plan inquiry from cleaningdigital.ca: '+name,_cc:FORM_CC,_template:'table',_captcha:'false',
        Name:name,email:email,Phone:phone,Website:website||'-',Message:message||'-','Selected plan':summary(),
        'One-time total':money(T.o)+' CAD','Monthly total':money(T.m)+' CAD/month','Quoted after call':T.por?String(T.por)+' item(s)':'-',Page:location.href};
      req=fetch(FORM_TO,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(fd)}).then(function(r){return r.json().catch(function(){return {}})}).then(function(j){if(String(j.success)==='false')throw new Error(j.message||'send failed')});
    }
    req.then(function(){ location.href=THANKS; })
      .catch(function(){
        btn.disabled=false;btn.textContent='Send my plan';
        var body=encodeURIComponent('Name: '+name+'\nEmail: '+email+'\nPhone: '+phone+'\nWebsite: '+(website||'-')+'\n\nMy plan:\n'+summary()+'\n\nOne-time: '+money(T.o)+'\nMonthly: '+money(T.m)+'/month\n\n'+message);
        err.innerHTML='Sorry, that did not send. <a href="mailto:karen@cleaningdigital.ca?cc='+FORM_CC+'&subject='+encodeURIComponent('My CleaningDigital plan')+'&body='+body+'">Email your plan to us instead</a> or call +1 (587) 812-5606.';
      });
  });

  document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-add]');if(!b)return;e.preventDefault();var id=b.getAttribute('data-add');if(has(id)&&!C[id].q){openDrawer();return}add(id);});
  [].forEach.call(document.querySelectorAll('[data-open-plan]'),function(b){b.addEventListener('click',function(e){e.preventDefault();openDrawer()})});
  if(location.hash==='#my-plan')openDrawer();
  render();
})();
