/* Contact page form: sends to the Google Apps Script mailer (emails to Karen + Nakul,
   confirmation to the visitor, new contact in the Vendasta CRM), then goes to thank-you.html. */
(function(){
  var MAILER='https://script.google.com/macros/s/AKfycbyb5kPnoFctjt7vnlnfkiqhSF4Z7bEmY3hO4IGvKztkG7nRdYSHAt45zwbaLgfIcm1vxQ/exec';
  var f=document.getElementById('contact-form'); if(!f) return;
  var err=f.querySelector('.cf-err'), btn=f.querySelector('.cf-btn');
  function val(n){return (f.elements[n]&&f.elements[n].value||'').trim()}
  function ev(name,p){try{window.gtag&&window.gtag('event',name,p||{})}catch(e){}}
  f.addEventListener('submit',function(e){
    e.preventDefault(); e.stopPropagation();
    if(f.elements._honey.value) return;
    var bad=[];
    ['name','email','message'].forEach(function(n){var el=f.elements[n],ok=!!val(n)&&(n!=='email'||/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(val(n)));el.setAttribute('aria-invalid',ok?'false':'true');if(!ok)bad.push(el)});
    if(bad.length){err.textContent='Please add your name, a valid email and a short message.';bad[0].focus();return}
    err.textContent=''; btn.disabled=true; btn.textContent='Sending...';
    var payload={form:'contact',name:val('name'),email:val('email'),phone:val('phone'),website:val('website'),service:val('service'),message:val('message'),page:location.href,_honey:''};
    fetch(MAILER,{method:'POST',body:JSON.stringify(payload)}).then(function(r){return r.json()}).then(function(j){
      if(!j||!j.ok) throw new Error((j&&j.error)||'send failed');
      try{sessionStorage.setItem('cdContactSent',JSON.stringify({name:payload.name,service:payload.service}))}catch(x){}
      ev('contact_form_submit',{service:payload.service||'none'});
      location.href='thank-you.html?from=contact';
    }).catch(function(){
      btn.disabled=false; btn.textContent='Send message';
      var body=encodeURIComponent('Name: '+payload.name+'\nPhone: '+payload.phone+'\nWebsite: '+payload.website+'\nInterested in: '+payload.service+'\n\n'+payload.message);
      err.innerHTML='Sorry, that did not send. Please <a href="mailto:karen@cleaningdigital.ca?cc=nakul@cleanningdigital.com&subject='+encodeURIComponent('Website inquiry')+'&body='+body+'">email us directly</a> or call +1 (587) 812-5606.';
    });
  });
})();
