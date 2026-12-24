"""Apply the MI-MINI overlay to an unmodified pinned Padavan 20210203 checkout."""
from pathlib import Path
import sys, re, shutil
src = Path(__file__).resolve().parents[1]/'src'
t = Path(sys.argv[1]).resolve()/'trunk'
w = t/'user/www/n56u_ribbon_fixed'
board=t/'configs/boards/MI-MINI'
kernel=board/'kernel-3.4.x.config'
flash=(t/'linux-3.4.x/drivers/mtd/ralink/ralink-flash-map.h').read_text()
for key,size in [('BOOT',0x30000),('CONFIG',65536),('FACTORY',65536)]:
    if int(re.search(r'MTD_'+key+r'_PART_SIZE\s+(0x\w+)',flash)[1],16)!=size:
        sys.exit('Unexpected flash layout')
if 'CONFIG_RT2880_FLASH_16M=y' not in kernel.read_text() or 'BOARD_MIMINI' not in (board/'board.mk').read_text():
    sys.exit('Wrong board')
variant = sys.argv[2] if len(sys.argv)>2 else "PRO"
if variant not in ("LITE","PRO","ADVANCED"): sys.exit("Unknown profile")
profile = (src.parent/"configs"/(variant.lower()+".config")).read_text()
template = (t/'configs/templates/MI-MINI.config').read_text()
for item in profile.splitlines():
    if item.startswith('CONFIG_TOOLCHAIN_DIR='): continue
    if item and item not in template.splitlines() and '#'+item not in template.splitlines():
        sys.exit('Unsupported option: '+item)
(t/'.config').write_text(profile.replace('@TOOLCHAIN@',str(t.parent/'toolchain-mipsel')))
def edit(path, before, after):
    s=path.read_text()
    if s.count(before)!=1: sys.exit(f'Unexpected {path} lookup {before}')
    path.write_text(s.replace(before,after))
edit(kernel,'CONFIG_MTD_STORE_PART_SIZ=0x80000','CONFIG_MTD_STORE_PART_SIZ=0x40000')
edit(kernel,'CONFIG_RALINK_MT7620_PLL600=y','# CONFIG_RALINK_MT7620_PLL600 is not set')
# MT7620 PPE checks this rate (packets/s) before binding eligible flows.
edit(kernel,'CONFIG_RA_HW_NAT_BINDING_THRESHOLD=20','CONFIG_RA_HW_NAT_BINDING_THRESHOLD=12')
h=t/'user/shared/defaults.h'
for octet in (1,100,244):
    edit(h,f'"192.168.1.{octet}"',f'"192.168.2.{octet}"')
edit(h,'"CST-8"','"UTC-7"')
d=t/'user/shared/defaults.c'
watchdog=t/'user/rc/watchdog.c'
edit(watchdog,'static void\nwatchdog_on_timer(void)',(src/'recovery.h').read_text()+'\nstatic void\nwatchdog_on_timer(void)')
edit(watchdog,'svc_timecheck();','''svc_timecheck();
    mr_check_uplink(1, IFNAME_5G_APCLI);
    mr_check_uplink(0, IFNAME_2G_APCLI);''')
edit(d,'"preferred_lang", "CN"','"preferred_lang", "VI"')
edit(t/'user/httpd/httpd.c','{"en", "EN"},','{"en", "EN"},\n\t{"vi", "VI"},')
for key,a,b in [('upnp_enable_x',1,0),('http_access',0,2),('rt_radio_x',1,0),('wl_radio_x',1,0)]:
    edit(d,f'"{key}", "{a}"',f'"{key}", "{b}"')
edit(w/'state.js','function show_banner(L3){', (src/'classic.js').read_text()+'\nfunction show_banner(L3){\n mrBanner();')
edit(w/'state.js','$("subMenu").innerHTML = menu2_code;', '$("subMenu").innerHTML = menu2_code; mrSidebar();')
for page in w.glob('*.asp'):
    text=page.read_text(errors='surrogateescape')
    if '/state.js' in text and '</head>' in text and 'name="viewport"' not in text:
        page.write_text(text.replace('</head>', '<meta name="viewport" content="width=device-width, initial-scale=1">\n</head>',1),errors='surrogateescape')
edit(w/'bootstrap/css/main.css','background-image: url("/bootstrap/img/asus_logo.png");','background-image: none;')
shutil.copy(src/'classic.css', w/'mr-2027.css')
for page in w.rglob('*.asp'):
    text=page.read_text(errors='surrogateescape')
    if '/state.js' in text and '</head>' in text:
        text=text.replace('</head>', '<link rel="stylesheet" href="/mr-2027.css">\n</head>',1)
        page.write_text(text,errors='surrogateescape')
dic=t/'user/www/dict/EN.footer'
edit(dic.with_name('EN.header'),'LANG_EN=English','LANG_EN=English\nLANG_VI=Tiếng Việt')
make=t/'user/www/Makefile'
rules='\n'.join(x for x in make.read_text().splitlines() if '/www/EN.dict' in x)
edit(make,rules,rules+'\n'+rules.replace('EN.footer','VI.footer').replace('EN.dict','VI.dict'))
edit(dic,'Web_Title=ZVMODELVZ Wireless Router','Web_Title=MiRouter Pro 2027')
dic=dic.with_name('VI.footer')
shutil.copy(dic.with_name('EN.footer'),dic)
vi=dict(line.split('=',1) for line in (src/'vi.txt').read_text().splitlines() if '=' in line)
lines=dic.read_text().splitlines()
missing=vi.keys()-{s.split('=')[0] for s in lines}
for key in missing: del vi[key]
dic.write_text('\n'.join(k+'='+vi[k] if (k:=s.partition('=')[0]) in vi else s for s in lines)+'\n')
untranslated={k for line in lines for k,sep,value in [line.partition('=')] if sep and value.strip() and not vi.get(k)}
if untranslated: sys.exit('Missing Vietnamese keys: '+str(untranslated))
ui=(src/'MiRouter.asp').read_text()
for page in re.findall(r'href="/([\w.-]+\.asp)',ui):
    if not (w/page).is_file(): sys.exit('Missing page '+page)
shutil.copy(src/'MiRouter.asp',w)
shutil.copy(src/'mrqos',t/'user/rc')
(t/'user/rc/mrqos').chmod(0o755)
edit(t/'user/rc/Makefile','romfs:\n','romfs:\n\t$(ROMFSINST) $(ROOTDIR)/user/rc/mrqos /sbin/mrqos\n')
edit(t/'build_firmware','\nmake dep\n','\nmake dep || exit 1\n')
print('MI-MINI partition layout verified. Vietnamese strings:',len(vi))
# Return valid JSON while retaining the JS object consumed by the native UI.
c=t/'user/httpd/web_ex.c'
s=c.read_text()
start=s.index('websWrite(wp, "{ lavg:')
end=s.index('LOAD_INT(info.loads[0])',start)
section=s[start:end].replace('0x%llx','%llu')
section=re.sub(r'\b([a-zA-Z][a-zA-Z0-9_]*):',lambda m:'\\"'+m[1]+'\\":',section)
c.write_text(s[:start]+section+s[end:])
(w/'mr-status.asp').write_text('<% json_system_status(); %>\n')

# Bundle the theme with state.js so ordinary pages need no extra script request.
edit(w/'state.js',"var theme=document.createElement('script');\n theme.src='/mr-theme-2027.js';document.head.appendChild(theme);",(src/'theme.js').read_text())

edit(w/'state.js','$("footer").innerHTML = footer_code;', '''$("footer").innerHTML = footer_code + '<div style="text-align:center;padding:10px;font-weight:bold">Design by Trường</div>';''')

for suffix, prefix, band in [('2g','rt','2,4 GHz'),('','wl','5 GHz')]:
    radio_page=w/f'Advanced_Wireless{suffix}_Content.asp'
    hint=('Ở nơi đông mạng, thử 20 MHz. Khi ít nhiễu, dùng 20/40 MHz.' if suffix else
          'Gần router, dùng 20/40/80 MHz với thiết bị hỗ trợ WiFi 5. Khi nhiễu, thử 40 hoặc 20 MHz.')
    controls=(src/'width.html').read_text().replace('PREFIX',prefix).replace('BAND_HINT',hint).replace('WIDE_VALUE','1' if suffix else '2')
    html=radio_page.read_text()
    pos=html.index('</select>',html.index(f'<select name="{prefix}_HT_BW"'))+len('</select>')
    radio_page.write_text(html[:pos]+controls+html[pos:])
    page = w/f'Advanced_WMode{suffix}_Content.asp'
    helper = (src/'repeater.html').read_text().replace('PREFIX',prefix).replace('BAND',band).replace('OTHER','' if suffix else '2g')
    text=page.read_text()
    start=text.index('<div class="alert alert-info"',text.index('id="tabMenu"'))
    end=text.index('</div>',start)
    help_html=text[text.index('>',start)+1:end]
    page.write_text(text[:start]+helper.replace('NATIVE_HELP',help_html)+text[end+6:])
    edit(page,'function setClientIP(num){',"""function setClientIP(num){
    mrSelectSource(wds_aplist[num]);""")
    edit(page,'function rescan(){','function rescan(){\n if(mrScanning)return;')
    edit(page,'function wds_scan(){','function wds_scan(){\n if(mrScanning)return;\n mrBusy(true);')
    edit(page,"url: '/wds_aplist", """cache:false, timeout:30000,
        complete:function(){mrBusy(false);},
        url: '/wds_aplist""")
    edit(page,'wds_aplist[i][0] = decodeURIComponent(wds_aplist[i][0]);',
         'try { wds_aplist[i][0] = decodeURIComponent(wds_aplist[i][0]); } catch(e) { /* Keep raw SSID */ }')
    edit(page,'setTimeout("wds_scan();", 1000);',"""wds_aplist=[["","","",""]];showLANIPList();
            document.getElementById('mrScanStatus').textContent='Quét thất bại. Chọn lại chế độ để thử lại.';""")
    edit(page,'success: function(response){\n\t\t\tshowLANIPList();','success: function(response){\n\t\t\tshowLANIPList(); mrNetworks();')
    edit(page,"+show_name+","+$j('<span>').text(show_name).html()+")
    edit(page,'LAN bridge</option>','Cầu nối LAN</option>')
    edit(page,'WAN (Wireless ISP)</option>','WAN qua WiFi (WISP)</option>')

wan=w/'Advanced_WAN_Content.asp'
edit(wan,'<tr id="row_wan_dns1">',(src/'dns.html').read_text()+'<tr id="row_wan_dns1">')
edit(wan,'<tr id="row_wan_dns1">',(src/'limits.html').read_text()+'<tr id="row_wan_dns1">')
edit(wan,'function applyRule(){','function applyRule(){\n if(!mrValidate())return;')
edit(d,'{ "wan_dns1_x", "" }','{ "mr_paused", "0" },\n\t{ "mr_rules", "" },\n\t{ "wan_dns1_x", "" }')
edit(t/'user/httpd/variables.c','{"wan_dns1_x",','{"mr_paused", "", NULL, EVM_RESTART_WAN},\n\t\t\t{"mr_rules", "", NULL, EVM_RESTART_WAN},\n\t\t\t{"wan_dns1_x",')
edit(c,'static void\nvalidate_cgi(', (src/'rules.h').read_text()+'\nstatic void\nvalidate_cgi(')
guard='if (!strcmp(v->name, "mr_paused") && strcmp(value, "0") && strcmp(value, "1")) continue; if (!strcmp(v->name, "mr_rules") && !mr_valid_rules(value)) continue;'
edit(c,'\t\t\t\tnvram_set(v->name, value);','\t\t\t{\n\t\t\t\t'+guard+'\n\t\t\t\tnvram_set(v->name, value);\n\t\t\t}')
edit(c,'\t\t/* check NVRAM value is changed */','\t\t'+guard+'\n\t\t/* check NVRAM value is changed */')
net=t/'user/rc/net_wan.c'
for event in ('up','down'):
    call='doSystem("%s %s %s %s", script_postw, "'+event+'", wan_ifname, wan_addr);'
    hook='eval("/sbin/mrqos", wan_ifname, "--'+event+'");'
    original='if (check_if_file_exist(script_postw))\n\t\t'+call
    edit(net,original,hook+'\n\t'+original)

state=w/'state.js'
edit(state,'$("tabMenu").innerHTML = tab_code;', '''$("tabMenu").innerHTML = tab_code;
        var active=document.querySelector('#tabMenu .active');
        if(active)active.parentNode.scrollLeft=Math.max(0,active.offsetLeft-active.parentNode.offsetLeft-20);''')
edit(state,'function get_system_info(){',(src/'history.js').read_text()+'\nfunction get_system_info(){\n if(document.hidden)return;\n if(window.mrScanning){mrSchedule();return;}')
edit(state,'function get_changed_status(){','function get_changed_status(){\n if(document.hidden)return;\n if(window.mrScanning){enableCheckChangedStatus();return;}')
edit(state,"url: '/status_internet.asp',","url: '/status_internet.asp', timeout:15000,")
edit(state,"error: function(xhr) {\n\t\t\t;\n\t\t},\n\t\tsuccess: function(response) {\n\t\t\tnotify_status_internet",
     """error: function(xhr) {
            disableCheckChangedStatus();
            if(!document.hidden)id_check_status=setTimeout(get_changed_status,15000);
        },
        success: function(response) {
            notify_status_internet""")
edit(state,'showSystemInfo(cpu_now,1);','mrSample(cpu_now.busy,sysinfo.ram);\n\tshowSystemInfo(cpu_now,1);')
schedule="id_system_info = setTimeout('get_system_info()', 2000);"
text=state.read_text()
if text.count(schedule)!=3: sys.exit('Unexpected polling code')
state.write_text(text.replace(schedule,'mrSchedule();'))

# Empty SSID requests a passive all-network survey. The driver interprets
# any nonempty value (including "1") as a specific network name.
radio=t/'user/httpd/ralink.c'
for rel in ('rtpci/3.0.X.X/mt76x2','rtsoc/2.7.X.X/rt2860v2'):
    path=t/'proprietary/rt_wifi'/rel/'common/cmm_info.c'
    data=path.read_bytes()
    for before,after in [
        (b'Ssid[MAX_LEN_OF_SSID +1];',b'Ssid[2*MAX_LEN_OF_SSID +3]; int mr_encoded = 0;'),
        (b'sprintf(Ssid, "0x");',b'mr_encoded = 1; sprintf(Ssid, "0x");'),
        (b'"%-33s", Ssid);',b'"%-*s", mr_encoded ? 67 : 33, Ssid);'),
        (b'((MAX_LEN_OF_BSS_TABLE)*max_len) + 100',b'((MAX_LEN_OF_BSS_TABLE+1)*(max_len+48)) + 100'),
        (b'if((strlen(msg)+100 ) >= BufLen)',b'if (strlen(msg)+max_len+48 >= BufLen || strlen(msg)+max_len+48 >= TotalLen)')]:
        if data.count(before)!=1: sys.exit('Unexpected survey driver '+repr(before))
        data=data.replace(before,after)
    path.write_bytes(data.replace(b'(idx < 14) && (idx < pBss->SsidLen)',b'(idx < MAX_LEN_OF_SSID) && (idx < pBss->SsidLen)'))
helper="""static void copy_field(char *dst, const char *line, int start, int width)
{
    memcpy(dst, line + start, width);
    dst[width] = 0;
    trim_r(dst);
}
"""
edit(radio,'#define SSURV_LINE_LEN\t',helper+(src/'survey.h').read_text()+'\n#define SSURV_LINE_LEN\t')
s=radio.read_text()
for band in ('5g','2g'):
    start=s.index('ej_wl_scan_'+band+'(')
    end=s.index('\n}',start)
    block=s[start:end]
    block=block.replace('"SiteSurvey=1"', '"SiteSurvey="')
    block=block[:block.index('#if defined(USE_WSC_WPS)')]+block[block.index('char site_chnl'):]
    block=block.replace('int len, line_len;', 'char *limit; int extra;')
    block=block.replace('memset(data, 0, 32);',
        'if (nvram_match("'+('wl' if band=='5g' else 'rt')+'_radio_x", "0"))\n'
        r'        return websWrite(wp, "[[\"\", \"\", \"\", \"\", \"OFF\"]]");'+'\n    memset(data, 0, 32);')
    for status in ('START','READ'):
        match=re.search(r'return websWrite\(wp, "\[%s\]",\s*empty\);',block)
        block=block[:match.start()]+r'return websWrite(wp, "[[\"\", \"\", \"\", \"\", \"'+status+r'\"]]");'+block[match.end():]
    block=block[:block.index('#if defined(USE_WSC_WPS)')]+"""retval += websWrite(wp, "[");
    {
        op = data;
        limit = data + (wrq.u.data.length < sizeof(data) ? wrq.u.data.length : sizeof(data));
        while ((sp = mr_scan_next(&op, limit, site_ssid, &extra)) != NULL)
        {
            """+block[block.index('memcpy(site_chnl'):]
    block=block.replace('memcpy(site_ssid, sp+4, 33);','sp += extra;')
    block=block[:block.index('site_line[line_len]')]+block[block.index('site_chnl[3]'):]
    block=block[:block.index('//\t\t\tdbg("%s')]+block[block.index('apCount++;'):]
    s=s[:start]+block+s[end:]
for before,after in [
    ('char site_signal[10];','char site_signal[10], security[24], phy_mode[10];'),
    ('memcpy(site_signal, sp+80, 9);','memcpy(site_signal, sp+80, 9);\n\t\t\tmr_scan_fields(sp, 80, security, phy_mode);'),
    (r'\"%s\"]", ssid_str, trim_r(site_bssid), trim_r(site_chnl), trim_r(site_signal));',
     r'\"%s\", \"%s\", \"%s\", %d]", ssid_str, trim_r(site_bssid), trim_r(site_chnl), trim_r(site_signal), security, phy_mode, mr_scan_width(sp, op));')]:
    if s.count(before)!=2: sys.exit('Survey mismatch '+before)
    s=s.replace(before,after)
radio.write_text(s)

# Translate visible text only. Preserve form values, API names and ASP directives.
import json
labels=json.loads((src/'literal-vi.json').read_text())
extra={}
def phrase(v,e):
    if v==e: return v
    if any(x in v+e for x in ('\n','\r')): raise ValueError(e)
    key=extra.setdefault((v,e),'MR_UI_'+str(len(extra)))
    return '<#'+key+'#>'
translations={}
for v,e in json.loads((src/'ui-en.json').read_text()).items():
    for band in ('2,4 GHz','5 GHz'):
        translations[v.replace('BAND',band)]=e.replace('BAND',band.replace(',','.'))
custom=re.compile('|'.join(map(re.escape,sorted(translations,key=len,reverse=True))))
def local_label(m):
    value=m[2]
    k=value.strip()
    if k in labels:
        value=value.replace(k,phrase(labels[k],k))
    return m[1]+value+m[3]
patterns=[
    re.compile(r'(>)([^<>\n]{1,220})(?=<)()'),
    re.compile(r'((?:placeholder|title|alt)=")([^"<\n]+)(")'),
    re.compile(r"""((?:alert|confirm|prompt)\(\s*["'])([^"'\n]+)(["'])""")]
for page in sorted(w.rglob('*')):
    if page.suffix not in ('.asp','.htm','.html','.js') or 'bootstrap' in page.parts or page.stat().st_size>150000:
        continue
    original=page.read_text(errors='surrogateescape')
    text=original
    if page.name in ('MiRouter.asp','state.js','Advanced_WAN_Content.asp',
                     'Advanced_WMode_Content.asp','Advanced_WMode2g_Content.asp',
                     'Advanced_Wireless_Content.asp','Advanced_Wireless2g_Content.asp'):
        text=custom.sub(lambda m:phrase(m[0],translations[m[0]]),text)
    if page.name=='MiRouter.asp':
        text=text.replace('lang="vi"','lang="'+phrase('vi','en')+'"')
    for pat in patterns:
        text=pat.sub(local_label,text)
    if text!=original:
        page.write_text(text,errors='surrogateescape')
for index,lang in enumerate(('VI','EN')):
    path=dic.with_name(lang+'.footer')
    with path.open('a') as out:
        out.write('\n'+''.join(key+'='+pair[index]+'\n' for pair,key in extra.items()))
from upgrade import install
install(t,w,src,edit)
