(function(){
  function read(k,d){try{return localStorage.getItem(k)||d}catch(e){return d}}
  function save(k,v){try{localStorage.setItem(k,v)}catch(e){}}
  var custom=document.getElementById('mrColor'),style=document.createElement('style');
  document.head.appendChild(style);
  var scheme=window.matchMedia('(prefers-color-scheme: dark)');
  scheme.addListener(function(){if(mode==='auto')paint(color)});
  var mode=read('mrTheme','classic'),color=read('mrColor','#0088cc');
  function paint(hex){
    if(!/^#[0-9a-f]{6}$/i.test(hex))hex='#0088cc';
    color=hex;
    var rgb=hex.match(/\w\w/g).map(function(v){return parseInt(v,16)});
    function mix(base,amount){
      return 'rgb('+rgb.map(function(v){return Math.round(v*(1-amount)+base*amount)}).join(',')+')'
    }
    var classic=color==='#0088cc';
    var root=document.documentElement.style;
    var luma=rgb[0]*.299+rgb[1]*.587+rgb[2]*.114;
    root.setProperty('--mr',classic?color:mix(0,Math.max(0,1-127/Math.max(1,luma))));
    root.setProperty('--mr-end',classic?'#0044bd':mix(0,Math.max(.32,1-88/Math.max(1,luma))));
    root.setProperty('--mr-link',classic?'#00659b':mix(0,Math.max(.22,1-90/Math.max(1,luma))));
    var dark=mode==='dark'||mode==='black'||(mode==='auto'&&scheme.matches);
    document.body.dataset.mrMode=mode;
    document.body.classList.toggle('mrNight',dark);
    if(custom)document.getElementById('mrMode').value=mode;
    style.textContent='.mrClassic :focus-visible{outline:2px solid var(--mr);outline-offset:2px}';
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
    document.getElementById('mrMode').onchange=function(){mode=this.value;save('mrTheme',mode);paint(color)};
    custom.oninput=function(){choose(custom.value)};
    document.getElementById('mrCode').onchange=function(){
      if(/^#[a-f0-9]{6}$/i.test(this.value))choose(this.value.toLowerCase());
      else this.value=color;
    };
    document.getElementById('theme').onclick=function(){mode=document.body.classList.contains('mrNight')?'light':'dark';save('mrTheme',mode);paint(color)};
    document.getElementById('mrReset').onclick=function(){mode='classic';save('mrTheme',mode);choose('#0088cc')};
  }
  paint(color);
  window.addEventListener('storage',function(e){
    if(e.key==='mrColor'||e.key==='mrTheme'){mode=read('mrTheme','classic');paint(read('mrColor','#0088cc'))}
  });
})();
