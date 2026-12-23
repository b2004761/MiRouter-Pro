(function(){
  function read(k,d){try{return localStorage.getItem(k)||d}catch(e){return d}}
  function save(k,v){try{localStorage.setItem(k,v)}catch(e){}}
  var custom=document.getElementById('mrColor'),style=document.createElement('style');
  document.head.appendChild(style);
  var mode=read('mrTheme','dark'),color=read('mrColor','#14b896');
  function paint(hex){
    if(!/^#[0-9a-f]{6}$/i.test(hex))hex='#14b896';
    color=hex;
    var rgb=hex.match(/\w\w/g).map(function(v){return parseInt(v,16)});
    function mix(base,amount){
      return 'rgb('+rgb.map(function(v){return Math.round(v*(1-amount)+base*amount)}).join(',')+')'
    }
    var deep=mix(0,.64),pale=mix(255,.64),dark=mode==='dark';
    style.textContent='#mrlink,.btn-primary,.nav-list>.active>a,.box-header,.box-header h2{background:'+deep+'!important;color:white!important;text-shadow:none!important}'+
      '#mrlink{border-bottom:3px solid '+color+'} .nav-tabs>.active>a{border-top:3px solid '+color+'!important}'+
      '.metrics{background:linear-gradient(120deg,'+deep+',#0b2431)} .metrics b{color:'+pale+'}'+
      'main#mrMain{--accent:'+(dark?pale:mix(0,.54))+'} #mrMain section{border-top:3px solid '+color+'} #mrMain strong{color:var(--accent)}'+
      '#mrMain :focus-visible{outline:3px solid var(--accent)}';
    if(!custom)return;
    document.body.classList.toggle('dark',dark);
    custom.value=color;
    document.getElementById('mrCode').value=color;
    document.getElementById('theme').textContent=dark?'Chuyển sang sáng':'Chuyển sang tối';
    document.querySelectorAll('[data-tone]').forEach(function(b){
      b.setAttribute('aria-pressed',String(b.dataset.tone===color))
    });
  }
  function choose(c){paint(c);save('mrColor',color)}
  if(custom){
    document.querySelectorAll('[data-tone]').forEach(function(btn){
      btn.style.background=btn.dataset.tone;
      btn.onclick=function(){choose(btn.dataset.tone)};
    });
    custom.oninput=function(){choose(custom.value)};
    document.getElementById('mrCode').onchange=function(){
      if(/^#[a-f0-9]{6}$/i.test(this.value))choose(this.value.toLowerCase());
      else this.value=color;
    };
    document.getElementById('theme').onclick=function(){mode=mode==='dark'?'light':'dark';save('mrTheme',mode);paint(color)};
    document.getElementById('mrReset').onclick=function(){mode='dark';save('mrTheme',mode);choose('#14b896')};
  }
  paint(color);
  window.addEventListener('storage',function(e){
    if(e.key==='mrColor'||e.key==='mrTheme'){mode=read('mrTheme','dark');paint(read('mrColor','#14b896'))}
  });
})();
