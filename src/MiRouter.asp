<!doctype html>
<html lang="vi"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>MiRouter Pro · Giao diện và tiện ích</title>
<link rel="stylesheet" href="/bootstrap/css/bootstrap.min.css">
<link rel="stylesheet" href="/bootstrap/css/main.css">
<script src="/jquery.js"></script><script src="/bootstrap/js/bootstrap.min.js"></script>
<script src="/state.js"></script><script src="/general.js"></script><script src="/popup.js"></script>
<script>var $j=jQuery.noConflict();function initial(){show_banner(0);show_menu(0,0,0);show_footer();}</script>
</head><body onload="initial()" onunload="unload_body()">
<div class="wrapper">
<div class="container-fluid" style="padding-right:0"><div class="row-fluid">
<div class="span3"><center><div id="logo"></div></center></div>
<div class="span9"><div id="TopBanner"></div></div></div></div>
<div id="Loading" class="popup_bg"></div>
<div class="container-fluid"><div class="row-fluid">
<div class="span3"><div class="well sidebar-nav side_nav" style="padding:0">
<ul id="mainMenu" class="clearfix"></ul><ul class="clearfix"><li><div id="subMenu" class="accordion"></div></li></ul></div></div>
<div class="span9"><div class="box well grad_colour_dark_blue">
<h2 class="box_head round_top">MiRouter Pro · Giao diện và tiện ích</h2>
<div class="round_bottom"><div id="tabMenu"></div><main class="mrTools">
<p>Thiết lập lần đầu qua LAN. <a href="/Advanced_System_Content.asp">Đổi mật khẩu quản trị</a> và đặt khóa riêng trước khi bật WiFi.</p>
<details open id="appearance"><summary>Màu giao diện</summary><button id="theme" class="btn btn-small">Sáng / tối</button>
<p>Chọn màu nhấn cho bảng điều khiển và các trang quản trị. Mỗi trình duyệt lưu lựa chọn riêng.</p>
<div class="tones">
<button data-tone="#14b896" aria-label="Ngọc bích"></button>
<button data-tone="#0088cc" aria-label="Xanh biển"></button>
<button data-tone="#8b5cf6" aria-label="Tím"></button>
<button data-tone="#e15380" aria-label="Hồng"></button>
<button data-tone="#f58a21" aria-label="Cam"></button>
<button data-tone="#63788d" aria-label="Xám"></button>
<label>Tùy chọn <input type="color" id="mrColor" value="#0088cc"></label>
<input id="mrCode" aria-label="Mã màu HEX" maxlength="7" size="8" spellcheck="false">
<button class="btn" id="mrReset">Mặc định</button></div></details>
<details><summary>Giới hạn tốc độ từng IPv4</summary>
<p>Dành cho chế độ Router. Giữ IP cố định qua DHCP và tắt tăng tốc NAT. Mỗi dòng ghi IP, tốc độ tải xuống và tải lên (64–100000 kbit/s). Tối đa 32 IP. Áp dụng khi WAN kết nối lại.</p>
<textarea id="rules" rows="3" placeholder="192.168.2.50,20000,5000"></textarea>
<button class="btn btn-primary" id="make">Tạo lệnh</button>
<p>Chèn kết quả vào đầu phần sau khi WAN kết nối trong <a href="/Advanced_Scripts_Content.asp">Kịch bản → post_wan_script.sh</a>, sau dòng #!/bin/sh. Lưu và kết nối lại WAN. Xóa dòng đã thêm và khởi động lại để gỡ.</p>
<textarea id="cmd" readonly rows="3" aria-label="Lệnh QoS"></textarea></details>
<details><summary>DNS và chặn quảng cáo</summary>
<p>Chọn nhà cung cấp DNS. Các truy vấn sẽ gửi đến dịch vụ đã chọn. Dán khối sau vào cấu hình dnsmasq tại <a href="/Advanced_DHCP_Content.asp">DHCP</a> và áp dụng. Xóa khối để hoàn tác. Thiết bị dùng DNS riêng có thể bỏ qua bộ lọc.</p>
<select id="dns" aria-label="DNS"><option value="94.140.14.14 94.140.15.15">AdGuard DNS · lọc quảng cáo</option><option value="1.1.1.1 1.0.0.1">Cloudflare</option><option value="8.8.8.8 8.8.4.4">Google</option></select>
<textarea id="conf" readonly rows="4" aria-label="Cấu hình DNS"></textarea></details>
<details><summary>Hẹn giờ khởi động lại</summary><p>Chọn giờ theo đồng hồ router rồi chép dòng vào Cron trong mục Dịch vụ. Bật Cron và lưu. Router sẽ ngắt mạng trong lúc khởi động lại hằng ngày.</p>
<input type="time" id="time" value="04:00" aria-label="Giờ khởi động"><textarea id="cron" rows="1" readonly aria-label="Lịch Cron"></textarea></details>

</main></div></div></div></div></div><div id="footer"></div></div>
<script>
(function(){
const el=id=>document.getElementById(id);
el('dns').onchange=()=>el('conf').value='no-resolv\n'+el('dns').value.split(' ').map(ip=>'server='+ip).join('\n');
el('dns').onchange();
el('time').oninput=()=>{let t=el('time').value.split(':');el('cron').value=t.length===2?Number(t[1])+' '+Number(t[0])+' * * * /sbin/reboot':''};
el('time').oninput();
el('make').onclick=()=>{
 const rows=el('rules').value.trim().split(/\r?\n/).map(x=>x.trim()),seen=new Set();
 const ok=rows.length<=32&&rows.every(row=>{
 if(!/^(\d{1,3}\.){3}\d{1,3},[1-9]\d{1,5},[1-9]\d{1,5}$/.test(row))return false;
 const [ip,d,u]=row.split(','),oct=ip.split('.');
 if(seen.has(ip)||oct.some(x=>+x>255||String(+x)!==x)||+oct[3]<1||+oct[3]>254)return false;
 seen.add(ip);return d>=64&&d<=100000&&u>=64&&u<=100000;
 });
 el('cmd').value=ok?'[ "$1" = up ] && /sbin/mrqos "$2" '+rows.join(' '):'Kiểm tra IP trùng, định dạng và tốc độ.';
};

})();
</script></body></html>
