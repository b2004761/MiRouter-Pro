"""Apply the MI-MINI overlay to an unmodified pinned Padavan-NG checkout."""
from pathlib import Path
import sys, re, shutil
src = Path(__file__).resolve().parents[1]/'src'
t = Path(sys.argv[1]).resolve()/'trunk'
w = t/'user/www/n56u_ribbon_fixed'
board = t/'configs/boards/XIAOMI/MI-MINI'
parts = re.findall(r'name:\s*"(\w+)",\s*offset:\s*(0x\w+),\s*size:\s*(0x\w+)',(board/'partitions.config').read_text())
if [(k,int(o,16),int(s,16)) for k,o,s in parts] != [
 ('Bootloader',0,196608),('Config',196608,65536),('Factory',262144,65536),
 ('Firmware',327680,16187392),('Storage',16515072,262144)]:
    sys.exit("Unexpected flash layout")
profile = (src/'profile').read_text()
template = (t/'configs/templates/XIAOMI/mi-mini.config').read_text()
for item in profile.splitlines():
    if item and item not in template.splitlines() and '#'+item not in template.splitlines():
        sys.exit('Unsupported option: '+item)
(t/'.config').write_text(profile)
def edit(path, before, after):
    s=path.read_text()
    if s.count(before)!=1: sys.exit(f'Unexpected {path} lookup {before}')
    path.write_text(s.replace(before,after))
h=t/'user/shared/defaults.h'
for octet in (1,2,244):
    edit(h,f'"192.168.1.{octet}"',f'"192.168.2.{octet}"')
edit(h,'"GMT0"','"UTC-7"')
d=t/'user/shared/defaults.c'
for key,a,b in [('telnetd',1,0),('enable_samba',1,0),('upnp_enable_x',1,0),('http_access',0,2),('rt_radio_x',1,0),('wl_radio_x',1,0)]:
    edit(d,f'"{key}", "{a}"',f'"{key}", "{b}"')
edit(w/'state.js','function show_banner(L3){', (src/'classic.js').read_text()+'\nfunction show_banner(L3){\n mrBanner();')
edit(w/'state.js','$("subMenu").innerHTML = menu2_code;', '$("subMenu").innerHTML = menu2_code; mrSidebar();')
for page in w.glob('*.asp'):
    text=page.read_text(errors='surrogateescape')
    if '/state.js' in text and '</head>' in text and 'name="viewport"' not in text:
        page.write_text(text.replace('</head>', '<meta name="viewport" content="width=device-width, initial-scale=1">\n</head>',1),errors='surrogateescape')
with (w/'bootstrap/css/main.css').open('a') as css:
    css.write('\n'+(src/'classic.css').read_text())
dic=t/'user/www/dict/EN.footer'
vi=dict(line.split('=',1) for line in (src/'vi.txt').read_text().splitlines() if '=' in line)
lines=dic.read_text().splitlines()
missing=vi.keys()-{s.split('=')[0] for s in lines}
if missing: sys.exit(str(missing))
dic.write_text('\n'.join(k+'='+vi[k] if (k:=s.partition('=')[0]) in vi else s for s in lines)+'\n')
edit(t/'user/www/Makefile','Web_Title=ZVMODELVZ Wireless Router','Web_Title=MiRouter Pro 1.0')
ui=(src/'MiRouter.asp').read_text()
for page in re.findall(r'href="/([\w.-]+\.asp)',ui):
    if not (w/page).is_file(): sys.exit('Missing page '+page)
shutil.copy(src/'MiRouter.asp',w)
shutil.copy(src/'mrqos',t/'user/rc')
(t/'user/rc/mrqos').chmod(0o755)
edit(t/'user/rc/Makefile','romfs:\n','romfs:\n\t$(ROMFSINST) $(ROOTDIR)/user/rc/mrqos /sbin/mrqos\n')
edit(t/'build_firmware.sh','\nmake dep\n','\nmake dep || exit 1\n')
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

shutil.copy(src/'theme.js',w/'mr-theme.js')

edit(w/'state.js','$("footer").innerHTML = footer_code;', '''$("footer").innerHTML = footer_code + '<div style="text-align:center;padding:10px;font-weight:bold">Design by Trường</div>';''')
