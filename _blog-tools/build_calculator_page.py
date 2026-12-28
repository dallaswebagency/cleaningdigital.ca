"""Builds cleaning-price-calculator.html, a free price calculator for every type of cleaning company.
Shell: booking-software-for-cleaning-companies.html (header/footer). Run from repo root:
    python3 _blog-tools/build_calculator_page.py
"""
import json, re, html

SLUG = 'cleaning-price-calculator'
SITE = 'https://cleaningdigital.ca/'
TITLE = 'Cleaning Price Calculator: What to Charge for Any Cleaning Job | CleaningDigital'
OGT = 'Cleaning Price Calculator for Cleaning Companies'
DESC = ('Free cleaning price calculator for cleaning companies. Work out what to charge for house, deep, move-out, '
        'vacation rental, office, carpet, window, pressure washing and post-construction jobs.')

FAQ = [
    ('How do I work out what to charge for a cleaning job?',
     'Estimate how many cleaner hours the job will take, multiply by the rate you charge per cleaner hour, then add any travel or supply fee. '
     'Check the total is above your minimum job price and that the profit left after paying your cleaners is enough to run the business.'),
    ('What should my rate per cleaner hour be?',
     'Start with what a cleaner hour costs you: wages, payroll costs, supplies, insurance, vehicles, software and marketing. '
     'Add the profit you want on top. Many owners find their real cost is far higher than the wage alone, so work it out once and update it each year.'),
    ('Are the starting numbers in this calculator real market prices?',
     'No. The starting rates and job times are example figures so the calculator works straight away. '
     'Change them to match your own team, your area and your costs before you quote anyone.'),
    ('Should I quote per hour or a flat price?',
     'Most customers prefer a flat price because they know what they will pay. You can still work it out from hours, as this calculator does, and show the customer one clear number.'),
    ('How much discount should I give recurring clients?',
     'It is your choice. Recurring clients save you sales time and the home stays cleaner between visits, so many companies give a small discount for weekly or biweekly visits. '
     'Set your own percentages in the home cleaning calculator.'),
    ('Can customers get an instant price like this on my website?',
     'Yes. Our booking software gives your website a booking form with instant prices by rooms, size, extras and how often they want a clean.'),
]

CSS = r"""<style id="calc-page">
.cc-hero{background:linear-gradient(180deg,#FCF3EE,#FAF0F1 60%,#fff);padding:52px 0 30px;position:relative;overflow:hidden}
.cc-hero:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(200,16,46,.12) 1px,transparent 1px);background-size:22px 22px;mask-image:linear-gradient(180deg,#000,transparent 80%);-webkit-mask-image:linear-gradient(180deg,#000,transparent 80%);pointer-events:none}
.cc-hero .container{position:relative;text-align:center;max-width:880px}
.cc-hero .crumbs{color:#7a6a6d;margin-bottom:16px}.cc-hero .crumbs a{color:#7a6a6d}
.cc-pill{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid #F0DCE0;color:var(--accent-dk);font:600 .85rem var(--body);padding:7px 14px;border-radius:99px}
.cc-pill i{width:8px;height:8px;border-radius:50%;background:var(--green);box-shadow:0 0 0 4px rgba(31,138,59,.15)}
.cc-hero h1{font-size:clamp(2.2rem,4.6vw,3.5rem);line-height:1.05;letter-spacing:-.02em;margin:16px 0 14px}
.cc-hero h1 span{color:var(--accent)}
.cc-hero .lead{font-size:1.12rem;color:#4d4245;max-width:40em;margin:0 auto}
.cc-wrap{padding:26px 0 70px}
.cc-tabs{display:flex;gap:10px;overflow-x:auto;padding:4px 2px 14px;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch}
.cc-tab{flex:1 0 auto;min-width:132px;scroll-snap-align:start;display:flex;flex-direction:column;align-items:flex-start;gap:8px;text-align:left;background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:14px 16px;cursor:pointer;font:600 .95rem/1.2 var(--head);color:var(--ink);transition:border-color .2s,background .2s,transform .2s}
.cc-tab:hover{border-color:var(--accent);transform:translateY(-2px)}
.cc-tab span{width:36px;height:36px;border-radius:10px;background:var(--tint);color:var(--accent);display:grid;place-items:center}
.cc-tab[aria-selected="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
.cc-tab[aria-selected="true"] span{background:rgba(255,255,255,.14);color:#FFB3C0}
.cc-grid{display:grid;grid-template-columns:1fr 400px;gap:26px;align-items:start;margin-top:10px}
.cc-grid>*{min-width:0}.cc-f{min-width:0}
.cc-panel{background:#fff;border:1px solid var(--line);border-radius:22px;padding:28px;box-shadow:0 24px 48px -40px rgba(31,20,22,.5)}
.cc-sec+.cc-sec{margin-top:26px;padding-top:24px;border-top:1px solid var(--line)}
.cc-sec h2{font-size:1.15rem;margin:0 0 4px}
.cc-sec>p{margin:0 0 16px;color:#7a6a6d;font-size:.92rem}
.cc-fields{display:grid;grid-template-columns:1fr 1fr;gap:16px 18px}
.cc-f{display:flex;flex-direction:column;gap:6px}
.cc-f.wide{grid-column:1/-1}
.cc-f label,.cc-f .cc-l{font:600 .9rem var(--body);color:var(--ink)}
.cc-f small{color:#8a7b7e;font-size:.8rem}
.cc-num{display:flex;align-items:stretch;border:1.5px solid var(--line);border-radius:12px;overflow:hidden;background:#fff;transition:border-color .2s}
.cc-num:focus-within{border-color:var(--accent)}
.cc-num button{flex:none;width:42px;border:0;background:#FAF6F6;color:var(--ink);font:600 1.2rem var(--body);cursor:pointer}
.cc-num button:hover{background:var(--tint);color:var(--accent)}
.cc-num input{flex:1;min-width:0;border:0;padding:11px 8px;font:600 1rem var(--body);text-align:center;color:var(--ink);background:transparent;-moz-appearance:textfield}
.cc-num input::-webkit-outer-spin-button,.cc-num input::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
.cc-num em{display:flex;align-items:center;padding:0 10px;font-style:normal;font-size:.82rem;color:#8a7b7e;background:#FAF6F6}
.cc-seg{display:flex;flex-wrap:wrap;gap:8px}
.cc-seg button{flex:1 1 auto;border:1.5px solid var(--line);background:#fff;border-radius:12px;padding:10px 12px;font:600 .9rem var(--body);color:var(--ink);cursor:pointer;transition:all .2s}
.cc-seg button[aria-pressed="true"]{border-color:var(--accent);background:var(--tint);color:var(--accent-dk)}
.cc-chips{display:flex;flex-wrap:wrap;gap:8px}
.cc-chip{display:inline-flex;align-items:center;gap:8px;min-height:40px;border:1.5px solid var(--line);background:#fff;border-radius:99px;padding:8px 14px;font:600 .88rem var(--body);color:#3d3436;cursor:pointer;transition:all .2s}
.cc-chip i{width:16px;height:16px;border-radius:5px;border:1.5px solid #C9BDBF;display:grid;place-items:center;font-style:normal;font-size:11px;color:#fff}
.cc-chip[aria-pressed="true"]{border-color:var(--accent);background:var(--tint);color:var(--accent-dk)}
.cc-chip[aria-pressed="true"] i{background:var(--accent);border-color:var(--accent)}
.cc-chip i:after{content:"\2713";opacity:0}.cc-chip[aria-pressed="true"] i:after{opacity:1}
.cc-res{position:sticky;top:104px;background:var(--navy);color:#fff;border-radius:22px;padding:28px;box-shadow:0 30px 60px -36px rgba(31,20,22,.9)}
.cc-res small.cc-k{display:block;font:700 .74rem var(--body);letter-spacing:.1em;text-transform:uppercase;color:#FF9FB0}
.cc-price{font:800 3.2rem/1 var(--head);letter-spacing:-.02em;margin:8px 0 4px;color:#fff}
.cc-price span{font:500 1rem var(--body);color:#D9C3C7;letter-spacing:0}
.cc-range{color:#E3D0D3;font-size:.95rem}
.cc-range b{color:#fff}
.cc-meta{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:20px 0}
.cc-meta div{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:12px 14px}
.cc-meta b{display:block;font:700 1.25rem var(--head);color:#fff}
.cc-meta span{font-size:.82rem;color:#D9C3C7}
.cc-lines{list-style:none;margin:0;padding:0;border-top:1px solid rgba(255,255,255,.14)}
.cc-lines li{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid rgba(255,255,255,.1);font-size:.93rem;color:#E3D0D3}
.cc-lines li b{color:#fff;font-weight:600;white-space:nowrap}
.cc-lines li.hl b{color:#7BE39A}
.cc-lines li.warn b{color:#FFB3B3}
.cc-rec{margin-top:16px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.cc-rec div{background:#fff;color:var(--ink);border-radius:12px;padding:10px;text-align:center}
.cc-rec small{display:block;font:600 .74rem var(--body);color:#7a6a6d}
.cc-rec b{font:800 1.05rem var(--head)}
.cc-note{margin-top:14px;font-size:.8rem;color:#C9AEB3;line-height:1.5}
.cc-acts{display:grid;gap:10px;margin-top:18px}
.cc-acts .btn{width:100%;justify-content:center;white-space:normal;text-align:center;line-height:1.3}
.cc-copy{background:transparent;border:1.5px solid rgba(255,255,255,.35);color:#fff;border-radius:99px;padding:11px;font:600 .92rem var(--body);cursor:pointer}
.cc-copy:hover{border-color:#fff}
.cc-bar{display:none}
.cc-how{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;counter-reset:s}
.cc-how>div{position:relative;background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px 22px}
.cc-how>div:before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--accent);color:#fff;font:700 1rem var(--head);margin-bottom:14px}
.cc-how h3{font-size:1.05rem;margin:0 0 6px}.cc-how p{margin:0;color:#5c5254;font-size:.94rem;line-height:1.55}
.cc-promo{display:grid;grid-template-columns:1.2fr .8fr;gap:30px;align-items:center;background:linear-gradient(140deg,var(--accent),var(--accent-dk));color:#fff;border-radius:26px;padding:44px}
.cc-promo h2{color:#fff;margin:8px 0 10px}.cc-promo p{color:#FBE3E7;margin:0}
.cc-promo .eyebrow{color:#FFD6DD}
.cc-promo-btns{display:grid;gap:12px}
.cc-promo-btns .btn{justify-content:center;white-space:normal;text-align:center}
@media (min-width:1061px){.cc-tabs{display:grid;grid-template-columns:repeat(7,1fr);overflow:visible}.cc-tab{min-width:0}}
@media (max-width:1060px){.cc-grid{grid-template-columns:1fr}.cc-res{position:static}.cc-how{grid-template-columns:1fr 1fr}}
@media (max-width:640px){
 .cc-hero{padding:30px 0 18px}
 .cc-tab{min-width:118px;padding:12px;font-size:.88rem}
 .cc-panel{padding:20px;border-radius:18px}
 .cc-fields{grid-template-columns:1fr}
 .cc-res{padding:22px;border-radius:18px}
 .cc-price{font-size:2.6rem}
 .cc-rec{gap:6px}.cc-rec div{padding:8px 4px}.cc-rec b{font-size:.98rem}
 .cc-meta b{font-size:1.1rem}
 .cc-how{grid-template-columns:1fr}
 .cc-promo{grid-template-columns:1fr;padding:28px 22px}
 .cc-bar{display:flex;position:fixed;left:12px;right:12px;bottom:12px;z-index:60;align-items:center;justify-content:space-between;gap:12px;background:var(--navy);color:#fff;border-radius:16px;padding:12px 16px;box-shadow:0 18px 40px -12px rgba(31,20,22,.6);text-decoration:none;transition:transform .3s,opacity .3s}
 .cc-bar.hide{transform:translateY(140%);opacity:0;pointer-events:none}
 .cc-bar small{display:block;font-size:.75rem;color:#D9C3C7}
 .cc-bar b{font:800 1.35rem var(--head);color:#fff}
 .cc-bar span{background:var(--accent);border-radius:99px;padding:8px 14px;font:600 .85rem var(--body)}
}
</style>"""

JS = r"""<script>(function(){
var root=document.getElementById('cc-app');if(!root)return;
function ic(p){return '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>'}
var ICONS={home:'<path d="M3 11l9-7 9 7v9a1 1 0 01-1 1h-5v-6H9v6H4a1 1 0 01-1-1z"/>',key:'<circle cx="8" cy="15" r="4"/><path d="M10.8 12.2L20 3M16 7l3 3M14 9l2 2"/>',bldg:'<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>',sofa:'<path d="M4 11V8a3 3 0 013-3h10a3 3 0 013 3v3"/><path d="M2 13a2 2 0 014 0v2h12v-2a2 2 0 014 0v5H2z"/>',win:'<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 12h16"/>',drop:'<path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.5 6-11 6-11z"/>',hammer:'<path d="M14 6l4 4M3 21l9-9M13 3l8 8-3 3-8-8z"/>'};
var C={
home:{n:'Home cleaning',ic:'home',rate:55,min:140,fee:0,rec:true,unit:'per clean',
 f:[{k:'type',t:'seg',l:'Type of clean',o:[['Standard',1],['Deep',1.6],['Move-in or move-out',1.9]],d:0,w:1},
    {k:'sqft',t:'num',l:'Home size',u:'sq ft',d:1800,min:300,max:10000,s:100},
    {k:'cond',t:'seg',l:'Condition',o:[['Light',.85],['Average',1],['Heavy',1.35]],d:1},
    {k:'bed',t:'num',l:'Bedrooms',d:3,min:0,max:12,s:1},{k:'bath',t:'num',l:'Bathrooms',d:2,min:0,max:10,s:.5},
    {k:'add',t:'chips',l:'Extras',w:1,o:[['Pets in the home','pets'],['Inside oven',.5],['Inside fridge',.5],['Inside cabinets',1],['Interior windows',1],['Baseboards',.75],['Laundry',.5]]}],
 h:function(v){var h=(v.sqft/1000*.8+v.bed*.3+v.bath*.5+.5)*v.type*v.cond;if(v.add.pets)h*=1.1;return h+v.addH}},
rental:{n:'Vacation rental',ic:'key',rate:55,min:90,fee:0,unit:'per turnover',
 f:[{k:'bed',t:'num',l:'Bedrooms',d:2,min:0,max:10,s:1},{k:'bath',t:'num',l:'Bathrooms',d:1,min:0,max:8,s:.5},
    {k:'beds',t:'num',l:'Beds to make',d:2,min:0,max:16,s:1},{k:'sqft',t:'num',l:'Size',u:'sq ft',d:1000,min:200,max:6000,s:100},
    {k:'add',t:'chips',l:'Extras',w:1,o:[['Laundry on site','laundry'],['Restock supplies',.25],['Hot tub check',.5],['Photo report for host',.15]]}],
 h:function(v){var h=.5+v.sqft/1000*.4+v.bed*.3+v.bath*.5+v.beds*.2;if(v.add.laundry)h+=v.beds*.25;return h+v.addH}},
office:{n:'Office and janitorial',ic:'bldg',rate:45,min:0,fee:0,office:true,unit:'per visit',
 f:[{k:'sqft',t:'num',l:'Space to clean',u:'sq ft',d:5000,min:500,max:200000,s:500},
    {k:'prod',t:'seg',l:'Level of cleaning',o:[['Routine',2500],['Detailed',1500],['Medical or high-touch',1100]],d:0,w:1},
    {k:'rest',t:'num',l:'Restrooms',d:2,min:0,max:40,s:1},{k:'kit',t:'num',l:'Kitchens or break rooms',d:1,min:0,max:20,s:1},
    {k:'vis',t:'num',l:'Visits per week',d:3,min:1,max:7,s:1},
    {k:'add',t:'chips',l:'Extras each visit',w:1,o:[['Floor scrubbing',.5],['Disinfect high-touch points',.25],['Window glass and entrances',.25]]}],
 h:function(v){return v.sqft/v.prod+v.rest*.25+v.kit*.25+v.addH}},
carpet:{n:'Carpet and upholstery',ic:'sofa',rate:85,min:150,fee:0,unit:'per job',
 f:[{k:'rooms',t:'num',l:'Rooms',d:3,min:0,max:30,s:1},{k:'hall',t:'num',l:'Hallways',d:1,min:0,max:10,s:1},
    {k:'stairs',t:'num',l:'Stairs',u:'steps',d:13,min:0,max:80,s:1},{k:'sofa',t:'num',l:'Sofas',d:0,min:0,max:10,s:1},
    {k:'love',t:'num',l:'Loveseats',d:0,min:0,max:10,s:1},{k:'chair',t:'num',l:'Chairs and recliners',d:0,min:0,max:20,s:1},
    {k:'rug',t:'num',l:'Area rugs',u:'sq ft',d:0,min:0,max:2000,s:10},
    {k:'add',t:'chips',l:'Treatments',w:1,o:[['Pet odour treatment','pet'],['Heavy stains','stain'],['Fabric protector','prot']]}],
 h:function(v){var h=.5+v.rooms*.4+v.hall*.2+v.stairs*.035+v.sofa*.75+v.love*.5+v.chair*.3+v.rug/100*.3;var m=1;if(v.add.pet)m+=.15;if(v.add.stain)m+=.1;if(v.add.prot)m+=.15;return h*m}},
window:{n:'Window cleaning',ic:'win',rate:70,min:150,fee:0,unit:'per job',
 f:[{k:'panes',t:'num',l:'Window panes',d:20,min:1,max:400,s:1},
    {k:'side',t:'seg',l:'Sides',o:[['Outside only',4],['Inside and out',7]],d:1},
    {k:'story',t:'seg',l:'Highest storey',o:[['1',1],['2',1.25],['3 or more',1.5]],d:1},
    {k:'screens',t:'num',l:'Screens',d:0,min:0,max:400,s:1},{k:'tracks',t:'num',l:'Tracks and sills',d:0,min:0,max:400,s:1},
    {k:'add',t:'chips',l:'Extras',w:1,o:[['Hard water stains','hard'],['Skylights',.5],['Post-construction residue','con']]}],
 h:function(v){var m=v.panes*v.side*v.story+v.screens*1+v.tracks*2;if(v.add.hard)m*=1.3;if(v.add.con)m*=1.4;return .25+m/60+v.addH}},
pressure:{n:'Pressure washing',ic:'drop',rate:90,min:200,fee:0,unit:'per job',
 f:[{k:'conc',t:'num',l:'Driveway or concrete',u:'sq ft',d:600,min:0,max:20000,s:50},
    {k:'house',t:'num',l:'House or siding',u:'sq ft',d:0,min:0,max:20000,s:100},
    {k:'deck',t:'num',l:'Deck or patio',u:'sq ft',d:0,min:0,max:5000,s:25},
    {k:'fence',t:'num',l:'Fence',u:'linear ft',d:0,min:0,max:3000,s:10},
    {k:'add',t:'chips',l:'Extras',w:1,o:[['Oil or rust stains','oil'],['Gutter brightening',1],['Sealing after washing','seal']]}],
 h:function(v){var h=.5+v.conc/500+v.house/900+v.deck/250+v.fence/80;if(v.add.oil)h+=.75;if(v.add.seal)h+=(v.conc+v.deck)/400;return h+v.addH}},
postcon:{n:'Post-construction',ic:'hammer',rate:60,min:250,fee:0,unit:'per job',
 f:[{k:'sqft',t:'num',l:'Size',u:'sq ft',d:2000,min:300,max:100000,s:100},
    {k:'phase',t:'seg',l:'Clean stage',o:[['Rough clean',.6],['Final clean',1],['Touch-up',.35]],d:1,w:1},
    {k:'panes',t:'num',l:'Windows inside and out',u:'panes',d:0,min:0,max:500,s:1},
    {k:'add',t:'chips',l:'Extras',w:1,o:[['Heavy dust and debris','heavy'],['Haul away small debris',1],['Pressure wash entry',1]]}],
 h:function(v){var h=v.sqft/250*v.phase;if(v.add.heavy)h*=1.3;return h+v.panes*8/60+v.addH}}
};
var order=['home','rental','office','carpet','window','pressure','postcon'];
var state={};order.forEach(function(k){var c=C[k],s={rate:c.rate,min:c.min,fee:c.fee,team:k==='home'||k==='rental'?2:k==='office'?1:2,pay:22,wk:15,bw:10,mo:5,v:{},add:{}};c.f.forEach(function(f){if(f.t==='num')s.v[f.k]=f.d;else if(f.t==='seg')s.v[f.k]=f.d});state[k]=s});
var cur=order.indexOf((location.hash||'').slice(1))>-1?location.hash.slice(1):'home';
var $=function(s,el){return (el||root).querySelector(s)};
function money(x){return '$'+(Math.round(x)).toLocaleString('en-CA')}
function money2(x){return '$'+x.toLocaleString('en-CA',{minimumFractionDigits:0,maximumFractionDigits:0})}
function hrs(x){var r=Math.round(x*4)/4;return (r%1?r.toFixed(2).replace(/0$/,''):r)+(r===1?' hr':' hrs')}
function num(f,val,extra){return '<div class="cc-f'+(f.w?' wide':'')+'"><label for="cc-'+f.k+'">'+f.l+'</label><div class="cc-num"><button type="button" data-step="-1" data-k="'+f.k+'" aria-label="Less '+f.l+'">\u2212</button><input id="cc-'+f.k+'" type="number" inputmode="decimal" data-k="'+f.k+'" value="'+val+'" min="'+(f.min||0)+'" max="'+(f.max||999999)+'" step="'+(f.s||1)+'">'+(f.u?'<em>'+f.u+'</em>':'')+'<button type="button" data-step="1" data-k="'+f.k+'" aria-label="More '+f.l+'">+</button></div>'+(extra||'')+'</div>'}
function render(){
 var c=C[cur],s=state[cur],h='';
 c.f.forEach(function(f){
  if(f.t==='num')h+=num(f,s.v[f.k]);
  else if(f.t==='seg')h+='<div class="cc-f'+(f.w?' wide':'')+'"><span class="cc-l">'+f.l+'</span><div class="cc-seg" role="group" aria-label="'+f.l+'">'+f.o.map(function(o,i){return '<button type="button" data-seg="'+f.k+'" data-i="'+i+'" aria-pressed="'+(s.v[f.k]===i)+'">'+o[0]+'</button>'}).join('')+'</div></div>';
  else if(f.t==='chips')h+='<div class="cc-f wide"><span class="cc-l">'+f.l+'</span><div class="cc-chips">'+f.o.map(function(o,i){return '<button type="button" class="cc-chip" data-chip="'+i+'" aria-pressed="'+(!!s.add[i])+'"><i></i>'+o[0]+'</button>'}).join('')+'</div></div>';
 });
 var p=num({k:'rate',l:'Your rate per cleaner hour',u:'$/hr',min:10,max:500,s:5},s.rate)+num({k:'team',l:'Cleaners on the job',min:1,max:20,s:1},s.team)
  +num({k:'fee',l:'Travel or supply fee',u:'$',min:0,max:1000,s:5},s.fee)+num({k:'min',l:'Minimum job price',u:'$',min:0,max:5000,s:10},s.min)
  +num({k:'pay',l:'Cleaner pay per hour',u:'$/hr',min:0,max:200,s:1,w:1},s.pay,'<small>Used to show your profit on the job. Not shown to customers.</small>');
 if(c.rec)p+=num({k:'wk',l:'Weekly discount',u:'%',min:0,max:50,s:1},s.wk)+num({k:'bw',l:'Every 2 weeks discount',u:'%',min:0,max:50,s:1},s.bw)+num({k:'mo',l:'Monthly discount',u:'%',min:0,max:50,s:1},s.mo);
 $('#cc-job').innerHTML=h;$('#cc-pricing').innerHTML=p;
 $('#cc-job-h').textContent=c.n+' job details';
 root.querySelectorAll('.cc-tab').forEach(function(t){var on=t.dataset.c===cur;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1});
 calc();
}
function vals(){var c=C[cur],s=state[cur],v={},addH=0,add={};c.f.forEach(function(f){if(f.t==='num')v[f.k]=+s.v[f.k]||0;else if(f.t==='seg')v[f.k]=f.o[s.v[f.k]][1];else if(f.t==='chips')f.o.forEach(function(o,i){if(s.add[i]){if(typeof o[1]==='number')addH+=o[1];else add[o[1]]=1}})});v.addH=addH;v.add=add;return v}
var last={};
function calc(){
 var c=C[cur],s=state[cur],v=vals(),h=Math.max(.5,c.h(v)),rate=+s.rate||0,team=Math.max(1,+s.team||1),fee=+s.fee||0,mn=+s.min||0;
 var labour=h*rate,raw=labour+fee,price=Math.max(raw,mn);price=Math.round(price/5)*5;var minUsed=raw<mn;
 var cost=h*(+s.pay||0),profit=price-cost,margin=price?profit/price*100:0;
 var r='';
 if(c.office){var mo=price*v.vis*52/12;r='<small class="cc-k">Recommended price</small><div class="cc-price">'+money(price)+' <span>per visit</span></div><div class="cc-range">About <b>'+money(mo)+'</b> a month for '+v.vis+' visit'+(v.vis>1?'s':'')+' a week</div>'}
 else r='<small class="cc-k">Recommended price</small><div class="cc-price">'+money(price)+' <span>'+c.unit+'</span></div><div class="cc-range">Quote between <b>'+money(price*.9)+'</b> and <b>'+money(price*1.1)+'</b></div>';
 r+='<div class="cc-meta"><div><b>'+hrs(h)+'</b><span>Total cleaner hours</span></div><div><b>'+hrs(h/team)+'</b><span>On site with '+team+' cleaner'+(team>1?'s':'')+'</span></div></div>';
 r+='<ul class="cc-lines"><li><span>Labour: '+hrs(h)+' \u00d7 '+money2(rate)+'</span><b>'+money(labour)+'</b></li>'+(fee?'<li><span>Travel or supply fee</span><b>'+money(fee)+'</b></li>':'')+(minUsed?'<li class="warn"><span>Raised to your minimum price</span><b>'+money(mn)+'</b></li>':'')
  +'<li><span>Cleaner pay ('+money2(+s.pay||0)+'/hr)</span><b>\u2212'+money(cost)+'</b></li><li class="'+(margin<30?'warn':'hl')+'"><span>Left after cleaner pay</span><b>'+money(profit)+' ('+Math.round(margin)+'%)</b></li></ul>';
 if(c.rec){var d=function(p){return money(Math.round(price*(1-p/100)/5)*5)};r+='<div class="cc-rec"><div><small>Weekly</small><b>'+d(s.wk)+'</b></div><div><small>Every 2 weeks</small><b>'+d(s.bw)+'</b></div><div><small>Monthly</small><b>'+d(s.mo)+'</b></div></div>'}
 r+='<p class="cc-note">'+(margin<30?'Under 30% left after cleaner pay can make it hard to cover supplies, insurance, travel and marketing. Check your rate. ':'')+'Starting figures are examples only. Change them to match your team, your area and your costs.</p>';
 r+='<div class="cc-acts"><button type="button" class="cc-copy" id="cc-copy">Copy this quote</button><a class="btn btn-invert btn-pill" href="booking-software-for-cleaning-companies">Show instant prices on your website</a></div>';
 $('#cc-out').innerHTML=r;
 var bar=document.getElementById('cc-bar');if(bar)bar.querySelector('b').textContent=money(price)+(c.office?' / visit':'');
 last={c:c,price:price,h:h,team:team,v:v};
 $('#cc-copy').onclick=function(){var t=c.n+' quote: '+money(price)+' '+c.unit+' (about '+hrs(h)+' of cleaning, '+hrs(h/team)+' on site with '+team+' cleaner'+(team>1?'s':'')+').';var b=this;function done(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy this quote'},1600)}if(navigator.clipboard)navigator.clipboard.writeText(t).then(done,done);else done()};
}
var tabs='';order.forEach(function(k){tabs+='<button type="button" class="cc-tab" role="tab" data-c="'+k+'" aria-controls="cc-calc"><span>'+ic(ICONS[C[k].ic])+'</span>'+C[k].n+'</button>'});
$('#cc-tabs').innerHTML=tabs;
$('#cc-tabs').addEventListener('click',function(e){var t=e.target.closest('.cc-tab');if(!t)return;cur=t.dataset.c;history.replaceState(null,'','#'+cur);render()});
$('#cc-tabs').addEventListener('keydown',function(e){var k=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!k)return;e.preventDefault();cur=order[(order.indexOf(cur)+k+order.length)%order.length];render();root.querySelector('.cc-tab[data-c="'+cur+'"]').focus()});
var PK=['rate','team','fee','min','pay','wk','bw','mo'];
function setv(k,val){var s=state[cur];if(PK.indexOf(k)>-1)s[k]=val;else s.v[k]=val}
root.addEventListener('input',function(e){var t=e.target;if(t.matches('input[data-k]')){setv(t.dataset.k,t.value===''?0:+t.value);calc()}});
root.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
 if(b.dataset.step){var inp=document.getElementById('cc-'+b.dataset.k),st=+inp.step||1,nv=Math.min(+inp.max,Math.max(+inp.min,(+inp.value||0)+st*(+b.dataset.step)));nv=Math.round(nv*100)/100;inp.value=nv;setv(b.dataset.k,nv);calc()}
 else if(b.dataset.seg){state[cur].v[b.dataset.seg]=+b.dataset.i;b.parentNode.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});calc()}
 else if(b.dataset.chip!==undefined){var a=state[cur].add,i=+b.dataset.chip;a[i]=!a[i];b.setAttribute('aria-pressed',!!a[i]);calc()}
});
var bar=document.getElementById('cc-bar');
if(bar&&'IntersectionObserver' in window){var inC=false,inO=false;function upd(){bar.classList.toggle('hide',!inC||inO)}new IntersectionObserver(function(en){inO=en[0].isIntersecting;upd()}).observe(document.getElementById('cc-out'));new IntersectionObserver(function(en){inC=en[0].isIntersecting;upd()}).observe(document.getElementById('cc-calc'))}
window.addEventListener('hashchange',function(){var h=location.hash.slice(1);if(order.indexOf(h)>-1&&h!==cur){cur=h;render()}});
root.classList.add('on');render();
})();</script>"""

def build_main():
    p = []
    p.append('<main id="main"><section class="cc-hero"><div class="container">'
             '<div class="crumbs"><a href="/">Home</a> / Resources / Cleaning price calculator</div>'
             '<span class="cc-pill"><i></i>Free tool for cleaning company owners</span>'
             '<h1>Cleaning price calculator: <span>what to charge for any job</span></h1>'
             '<p class="lead">Pick your type of cleaning, enter the job details and your rates. You get a recommended price, a range to quote, '
             'how many cleaner hours it takes and what is left after paying your team.</p></div></section>')
    p.append('<section class="cc-wrap" id="cc-calc"><div class="container" id="cc-app">'
             '<div class="cc-tabs" id="cc-tabs" role="tablist" aria-label="Type of cleaning"></div>'
             '<noscript><p class="lead" style="text-align:center">Please turn on JavaScript to use the calculator.</p></noscript>'
             '<div class="cc-grid"><div class="cc-panel">'
             '<div class="cc-sec"><h2 id="cc-job-h">Job details</h2><p>Tell us about the job. Change any number to match it.</p><div class="cc-fields" id="cc-job"></div></div>'
             '<div class="cc-sec"><h2>Your pricing</h2><p>Set these once for your business. Each type of cleaning keeps its own numbers.</p><div class="cc-fields" id="cc-pricing"></div></div>'
             '</div><aside class="cc-res" id="cc-out" aria-live="polite"></aside></div></div></section>'
             '<a class="cc-bar hide" id="cc-bar" href="#cc-out"><div><small>Recommended price</small><b>$0</b></div><span>See breakdown</span></a>')
    how = [('Estimate the cleaner hours', 'Each type of cleaning uses its own job times, from square feet and rooms to window panes and stairs. Extras add time on top.'),
           ('Apply your rate', 'Cleaner hours are multiplied by your rate per cleaner hour, plus any travel or supply fee. Prices round to the nearest $5.'),
           ('Check your minimum', 'If the job comes in under your minimum price, the calculator raises it so small jobs still pay.'),
           ('See what is left', 'Your cleaner pay is taken off so you can see the money left to cover supplies, insurance, marketing and profit.')]
    p.append('<section class="alt"><div class="container"><div class="sec-head center"><span class="eyebrow rv">How it works</span>'
             '<h2 class="rv">How the calculator works out your price</h2>'
             '<p class="lead rv">Simple maths you can check, so you can explain every quote with confidence.</p></div>'
             '<div class="cc-how">' + ''.join(f'<div class="rv"><h3>{t}</h3><p>{d}</p></div>' for t, d in how) + '</div></div></section>')
    p.append('<section><div class="container"><div class="cc-promo rv"><div><span class="eyebrow">Let customers price it themselves</span>'
             '<h2>Put instant prices on your own website</h2>'
             '<p>Our <a class="link" href="booking-software-for-cleaning-companies" style="color:#fff">booking app for cleaning business</a> owners gives customers an exact price by rooms, size, extras and how often they want a clean, then lets them book and pay online.</p></div>'
             '<div class="cc-promo-btns"><a class="btn btn-invert btn-pill" href="booking-software-for-cleaning-companies">See the booking software</a>'
             '<a class="btn btn-outline-light btn-pill" href="book-a-call">Book a free call</a></div></div></div></section>')
    faq = ''.join(f'\n<details class="rv"><summary><span class="fq-q">{html.escape(q, quote=False)}</span></summary>\n<p>{html.escape(a, quote=False)}</p></details>' for q, a in FAQ)
    p.append('<section class="faq-sec alt"><div class="container faq-grid"><div class="faq-side"><span class="eyebrow rv">FAQ</span>'
             '<h2 class="rv">Pricing questions cleaning owners ask</h2>'
             '<p class="lead rv">Something else on your mind? Email <a href="mailto:nick@cleaningdigital.ca">nick@cleaningdigital.ca</a>.</p>'
             '<div class="faq-help rv"><b>Want more booked jobs at these prices?</b><p>We help cleaning companies get found and booked online.</p>'
             '<a class="btn btn-primary btn-pill" href="book-a-call">Book a discovery call</a></div></div><div class="faq">' + faq + '</div></div></section>')
    return '\n'.join(p)

shell = open('booking-software-for-cleaning-companies.html', encoding='utf-8').read()
b = shell.find('<main'); e = shell.find('</main>')
out = shell[:b] + build_main() + shell[e:]
out = re.sub(r'<style id="bk-page">.*?</style>', '', out, flags=re.S)
out = out.replace('</head>', CSS + '</head>', 1).replace('</body>', JS + '</body>', 1)
out = out.replace(' aria-current="page">Booking and scheduling app</a>', '>Booking and scheduling app</a>')
out = out.replace('<a href="services" class="active" aria-current="page">', '<a href="services">')
out = re.sub(r'<title>[^<]*</title>', f'<title>{TITLE}</title>', out, count=1)
for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    out = re.sub(r'(<meta ' + re.escape(attr) + r' content=")[^"]*(")', lambda m: m.group(1) + html.escape(DESC, quote=True) + m.group(2), out, count=1)
for attr in ('property="og:title"', 'name="twitter:title"'):
    out = re.sub(r'(<meta ' + re.escape(attr) + r' content=")[^"]*(")', lambda m: m.group(1) + OGT + m.group(2), out, count=1)
out = out.replace(SITE + 'booking-software-for-cleaning-companies"', SITE + SLUG + '"')
out = out.replace('assets/og/booking-software-for-cleaning-companies.jpg', f'assets/og/{SLUG}.jpg')
app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Cleaning Price Calculator",
       "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "url": SITE + SLUG, "description": DESC,
       "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CAD"},
       "publisher": {"@id": SITE + "#organization"}}
faq = {"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
    {"@type": "ListItem", "position": 2, "name": "Cleaning price calculator", "item": SITE + SLUG}]}
lds = re.findall(r'<script type="application/ld\+json">.*?</script>', out, re.S)
head = [x for x in lds if '"SoftwareApplication"' in x or '"FAQPage"' in x or '"BreadcrumbList"' in x]
assert len(head) == 3, len(head)
for old, new in zip(head, [app, faq, crumbs]):
    out = out.replace(old, '<script type="application/ld+json">' + json.dumps(new, ensure_ascii=False) + '</script>', 1)
open(SLUG + '.html', 'w', encoding='utf-8').write(out)
print('written', SLUG + '.html', len(out))
