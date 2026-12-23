<!doctype html>
<html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>MiRouter Pro · Tổng quan</title>
<style>
*{box-sizing:border-box}body{--bg:#edf3f5;--fg:#122d3b;--sub:#455f6d;--box:white;--accent:#096c56;--line:#dae5e6;background:var(--bg);color:var(--fg);margin:0;font:16px/1.55 system-ui,sans-serif}
body.dark{--bg:#08191f;--box:#112930;--fg:#f1fafa;--sub:#b2c8cc;--accent:#6df0c4;--line:#2c4851}
main{max-width:1060px;margin:auto;padding:22px}header,.flex{display:flex;align-items:center;gap:14px;justify-content:space-between;flex-wrap:wrap}
strong{letter-spacing:-.6px;font-size:21px}small,p{color:var(--sub)}h1{font-size:clamp(24px,5vw,38px);margin:30px 0 10px;letter-spacing:-1px}
h2{font-size:17px;margin:0 0 10px}section,details{background:var(--box);border:1px solid var(--line);border-radius:18px;padding:20px;min-width:0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:12px;margin:16px 0}
nav a{display:block;padding:9px 0;border-top:1px solid var(--line)}nav a:after{content:'↗';float:right}
a,summary{color:var(--accent);font-weight:600;text-decoration:none;cursor:pointer}a:hover{text-decoration:underline}
button,select,input,textarea{font:inherit;border-radius:9px;padding:9px 12px;background:var(--bg);color:var(--fg);border:1px solid var(--line)}
button{cursor:pointer}button:hover{border-color:var(--accent)}textarea{display:block;width:100%;margin:10px 0;font:14px/1.6 monospace}
.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(135px,1fr));gap:12px;padding:22px;border-radius:20px;background:#073946;color:#ddf6f4}
b{display:block;color:#80fad3;font-size:24px;font-variant-numeric:tabular-nums}
details{margin:10px 0}#status{font-size:13px;color:var(--sub)}input{max-width:100%}
@media(max-width:520px){main{padding:14px}section,details{padding:16px}}
.tones,.tones label{display:flex;flex-wrap:wrap;align-items:center;gap:12px}
.tones button[data-tone]{width:35px;height:35px;border:2px solid var(--box);border-radius:50%}
.tones [aria-pressed=true]{outline:2px solid var(--fg)}
#mrColor{width:48px;padding:1px;height:38px;cursor:pointer}
#mrCode{font:16px monospace}
</style>
<body><main id="mrMain">
<header><strong>◉ MiRouter Pro 1.0<small style="display:block;font-size:13px;letter-spacing:.05em">Design by Trường</small></strong><button id="theme">Sáng / tối</button></header>
<details id="appearance"><summary>Màu giao diện</summary>
<p>Chọn màu nhấn cho bảng điều khiển và các trang quản trị. Mỗi trình duyệt lưu lựa chọn riêng.</p>
<div class="tones">
<button data-tone="#14b896" aria-label="Ngọc bích"></button>
<button data-tone="#2580f4" aria-label="Xanh biển"></button>
<button data-tone="#8b5cf6" aria-label="Tím"></button>
<button data-tone="#e15380" aria-label="Hồng"></button>
<button data-tone="#f58a21" aria-label="Cam"></button>
<button data-tone="#63788d" aria-label="Xám"></button>
<label>Tùy chọn <input type="color" id="mrColor" value="#14b896"></label>
<input id="mrCode" aria-label="Mã màu HEX" maxlength="7" size="8" spellcheck="false">
<button id="mrReset">Mặc định</button></div></details>
<h1>Tổng quan mạng</h1>
<div class="flex"><small>Xiaomi MI-MINI · MT7620</small><span id="status" role="status">Đang đọc dữ liệu…</span></div>
<div class="metrics">
<div>CPU<b id="cpu">—</b></div><div>RAM trống<b id="ram">—</b></div>
<div>WiFi 2.4 / 5 GHz<b id="radio">—</b></div><div>Đã chạy<b id="up">—</b></div></div>
<p>Thiết lập lần đầu qua LAN. <a href="/Advanced_System_Content.asp">Đổi mật khẩu quản trị</a>, đặt khóa WiFi riêng và chọn đúng quốc gia trước khi bật sóng.</p>
<nav class="grid">
<section><h2>WiFi & vùng phủ</h2>
<a href="/Advanced_Wireless2g_Content.asp">WiFi 2.4 GHz</a><a href="/Advanced_Wireless_Content.asp">WiFi 5 GHz</a>
<a href="/Advanced_WMode2g_Content.asp">Cầu nối / AP Client 2.4 GHz</a><a href="/Advanced_WMode_Content.asp">Cầu nối / AP Client 5 GHz</a>
<a href="/Advanced_WGuest_Content.asp">WiFi khách 5 GHz</a><a href="/Advanced_WGuest2g_Content.asp">WiFi khách 2.4 GHz</a></section>
<section><h2>Kết nối & lưu lượng</h2>
<a href="/index.asp">Bản đồ mạng và thiết bị</a><a href="/Main_TrafficMonitor_realtime.asp">Lưu lượng trực tiếp</a>
<a href="/Advanced_WAN_Content.asp">WAN và tăng tốc NAT</a><a href="/Advanced_DHCP_Content.asp">DHCP, IP cố định và DNS</a>
<a href="/Advanced_InetDetect_Content.asp">Tự nối lại khi mất Internet</a><a href="/Advanced_OperationMode_Content.asp">Chế độ Router / AP</a></section>
<section><h2>Quản trị</h2>
<a href="/vpncli.asp">VPN máy khách</a><a href="/vpnsrv.asp">Máy chủ VPN</a>
<a href="/Advanced_MACFilter_Content.asp">Lọc thiết bị theo MAC</a><a href="/Advanced_AiDisk_samba.asp">USB và chia sẻ SMB</a>
<a href="/Advanced_Services_Content.asp">Dịch vụ và lịch Cron</a>
<a href="/Advanced_SettingBackup_Content.asp">Sao lưu và khôi phục</a>
<a href="/Advanced_FirmwareUpgrade_Content.asp">Nâng cấp firmware</a><a href="/Main_LogStatus_Content.asp">Nhật ký</a></section>
</nav>
<details><summary>Giới hạn tốc độ từng IPv4</summary>
<p>Dành cho chế độ Router. Giữ IP cố định qua DHCP và tắt tăng tốc NAT. Mỗi dòng ghi IP, tốc độ tải xuống và tải lên (64–100000 kbit/s). Tối đa 32 IP. Áp dụng khi WAN kết nối lại.</p>
<textarea id="rules" rows="3" placeholder="192.168.2.50,20000,5000"></textarea>
<button id="make">Tạo lệnh</button>
<p>Chèn kết quả vào đầu phần sau khi WAN kết nối trong <a href="/Advanced_Scripts_Content.asp">Kịch bản → post_wan_script.sh</a>, sau dòng #!/bin/sh. Lưu và kết nối lại WAN. Xóa dòng đã thêm và khởi động lại để gỡ.</p>
<textarea id="cmd" readonly rows="3" aria-label="Lệnh QoS"></textarea></details>
<details><summary>DNS và chặn quảng cáo</summary>
<p>Chọn nhà cung cấp DNS. Các truy vấn sẽ gửi đến dịch vụ đã chọn. Dán khối sau vào cấu hình dnsmasq tại <a href="/Advanced_DHCP_Content.asp">DHCP</a> và áp dụng. Xóa khối để hoàn tác. Thiết bị dùng DNS riêng có thể bỏ qua bộ lọc.</p>
<select id="dns" aria-label="DNS"><option value="94.140.14.14 94.140.15.15">AdGuard DNS · lọc quảng cáo</option><option value="1.1.1.1 1.0.0.1">Cloudflare</option><option value="8.8.8.8 8.8.4.4">Google</option></select>
<textarea id="conf" readonly rows="4" aria-label="Cấu hình DNS"></textarea></details>
<details><summary>Hẹn giờ khởi động lại</summary><p>Chọn giờ theo đồng hồ router rồi chép dòng vào Cron trong mục Dịch vụ. Bật Cron và lưu. Router sẽ ngắt mạng trong lúc khởi động lại hằng ngày.</p>
<input type="time" id="time" value="04:00" aria-label="Giờ khởi động"><textarea id="cron" rows="1" readonly aria-label="Lịch Cron"></textarea></details>
<p>Padavan-NG · MI-MINI · <a href="/Advanced_System_Info.asp">Thông tin hệ thống</a></p></main>
<script>
const el=id=>document.getElementById(id);
let last;
function update(s){
 const diff=last?s.cpu.total-last.total:0;
 el('cpu').textContent=diff>0?Math.max(0,Math.min(100,Math.round(100*(s.cpu.busy-last.busy)/diff)))+'%':'—';
 last=s.cpu;
 el('ram').textContent=(s.ram.free/1024).toFixed(1)+' MiB';
 el('radio').textContent=[s.wifi2,s.wifi5].map(w=>w.state?'Bật':'Tắt').join(' / ');
 el('up').textContent=s.uptime.days+'n '+s.uptime.hours+'g '+s.uptime.minutes+'p';
 el('status').textContent='Cập nhật '+new Date().toLocaleTimeString('vi-VN');
}
async function poll(){
 try{
 const r=await fetch('/mr-status.asp',{cache:'no-store',signal:AbortSignal.timeout(8000)});
 if(!r.ok)throw Error();
 update(await r.json());
 }catch(e){el('status').textContent='Dữ liệu cũ · kiểm tra kết nối hoặc đăng nhập lại'}
 setTimeout(poll,4000);
}
poll();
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
</script><script src="/mr-theme.js"></script></body></html>
