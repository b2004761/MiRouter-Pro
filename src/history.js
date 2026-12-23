var mrHistory=[];
function mrInterval(){
 var interval=document.getElementById('mrInterval');
 return interval ? Number(interval.value)*1000 : 2000;
}
function mrSchedule(){
 clearTimeout(id_system_info);
 if(!document.hidden)id_system_info=setTimeout(get_system_info,mrInterval());
}
document.addEventListener('visibilitychange',function(){
 if(!document.body.classList.contains('mrClassic'))return;
 clearTimeout(id_system_info);
 disableCheckChangedStatus();
 if(!document.hidden){
   mrSchedule();
   enableCheckChangedStatus();
 }
});
function mrSample(busy,ram){
 var graph=document.getElementById('mrHistory');
 if(!graph||document.hidden||!ram.total||!isFinite(busy)||busy<0||busy>100)return;
 var used=Math.round(ram.used*100/ram.total);
 if(!isFinite(used)||used<0||used>100)return;
 mrHistory.push([busy,used]);
 if(mrHistory.length>60)mrHistory.shift();
 var ctx=graph.getContext('2d');
 ctx.clearRect(0,0,600,110);
 ctx.lineWidth=2;
 ['#50bbff','#42e5ac'].forEach(function(color,index){
   ctx.strokeStyle=color;
   ctx.beginPath();
   mrHistory.forEach(function(pair,i){
     var x=595-(mrHistory.length-i-1)*10,y=105-pair[index];
     if(i===0)ctx.moveTo(x-2,y);
     ctx.lineTo(x,y);
   });
   ctx.stroke();
 });
 document.getElementById('mrSample').textContent='CPU '+busy+'% · RAM '+used+'%';
}
