function mrBanner(){
 if(window!==window.top)return;
 document.body.classList.add('mrClassic');
 var logo=document.getElementById('logo');
 if(logo)logo.style.backgroundImage='none';
 if(logo){
   logo.innerHTML='<a href="/index.asp"><svg width="34" height="34" viewBox="0 0 32 32" aria-hidden="true"><path d="M3 11Q16 0 29 11M7 16Q16 8 25 16M11 21Q16 16 21 21" stroke="white" stroke-width="3" stroke-linecap="round" fill="none"/><circle cx="16" cy="26" r="2.4" fill="white"/></svg><b>MiRouter <em>Pro</em><small>Design by Trường</small></b></a>';
 }
 var theme=document.createElement('script');
 theme.src='/mr-theme-2027.js';document.head.appendChild(theme);
}
function mrSidebar(){
 var root=document.querySelector('.side_nav');
 if(!root||document.getElementById('mrNav'))return;
 var menu=document.getElementById('mainMenu');
 var here=location.pathname==='/MiRouter.asp';
 var advanced=document.getElementById('option7');
 (advanced||menu).insertAdjacentHTML(advanced?'beforebegin':'beforeend','<li'+(here?' class="active"':'')+'><a href="/MiRouter.asp"><i class="icon-tint"></i>&nbsp;&nbsp;Giao diện và tiện ích</a></li>');
 var selected=root.querySelector('#subMenu a[style]');
 if(selected)selected.setAttribute('aria-current','page');
 var toggle=document.createElement('button');
 toggle.id='mrNav';toggle.className='btn';toggle.type='button';
 toggle.textContent='☰  Danh mục quản trị';toggle.setAttribute('aria-expanded','false');
 toggle.onclick=function(){toggle.setAttribute('aria-expanded',String(root.classList.toggle('mrOpen')))};
 root.parentNode.insertBefore(toggle,root);
 if(/Advanced_(Wireless|WMode)(2g)?_Content\.asp$/.test(location.pathname)){
   var box=document.querySelector('.box');if(box)box.classList.add('mrRadio');
 }
}
