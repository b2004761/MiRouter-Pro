"""Render native Padavan ASP pages offline. Provide a www tree extracted from this build."""
import json, mimetypes, os, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
web=Path(sys.argv[1]).resolve()
labels=dict(s.split('=',1) for s in (web/'EN.dict').read_text().splitlines() if '=' in s)
nv=dict(log_float_ui='0',sw_mode='1',wan_proto='dhcp',nvram_manual='0',firmver_sub='3.4.3.9 · MI-MINI')
for prefix in ('rt_','wl_'):
    nv.update({prefix+k:v for k,v in dict(radio_x='1',guest_enable='0',radio_date_x='1111111',radio_time_x='00002359',radio_time2_x='00002359',ssid='MiRouter_Pro',wpa_psk='demoOnly123',wpa_mode='2',auth_mode='psk',crypto='aes',country_code='GB',gmode='5',closed='0',channel='6' if prefix=='rt_' else '36',TxPower='100',wpa_gtk_rekey='3600',wep_x='0',HT_BW='1',ht_bw='1').items()})
status=dict(lavg='0.01 0.02 0.04',uptime=dict(days=0,hours=1,minutes=25),ram=dict(total=126724,free=95420,used=31304,buffers=3000,cached=4100),swap=dict(sw_total=0,sw_free=0),cpu=dict(busy=12,total=100,user=6,nice=0,system=6,idle=88,iowait=0,irq=0,sirq=0),wifi2=dict(state=1,guest=0),wifi5=dict(state=1,guest=0))
def hook(m):
    x=m[1].strip()
    args=re.findall('"([^"]*)"',x)
    if 'firmware_caps_hook' in x:
        caps='support_5g_11ac support_5g_radio support_ipv6 support_storage support_usb found_app_ftpd found_app_smbd found_support_ipset'.split()
        names=set(re.findall(r'\b((?:support_|found_|board_)\w+)', ''.join((web/p).read_text() for p in ('state.js','general.js','wireless.js','wireless_2g.js','Advanced_Wireless_Content.asp'))))
        return ''.join('function %s(){return %d;}'%(k,3 if k=='support_num_ephy' else int(k in caps)) for k in names)
    if 'json_system_status' in x:
        status['cpu']['total']+=100
        status['cpu']['busy']+=12
        return json.dumps(status)
    if 'nvram_double_match' in x: return args[-1] if nv.get(args[1])==args[2] and nv.get(args[4])==args[5] else ''
    if 'nvram_match' in x: return args[-1] if nv.get(args[1])==args[2] else ''
    if 'nvram' in x and len(args)>=2:return nv.get(args[1],'')
    return ''
def serve(r):
    url=urlsplit(r.request.url)
    path=(web/url.path.lstrip('/')).resolve()
    if url.hostname!='mock' or not path.is_relative_to(web) or not path.is_file() or r.request.method!='GET':
        return r.fulfill(status=404,body='')
    if path.suffix in ('.asp','.js'):
        data=re.sub(r'<%(.+?)%>',hook,path.read_text(),flags=re.S)
        data=re.sub(r'<#(.*?)#>',lambda m:labels.get(m[1],m[1]),data)
        return r.fulfill(body=data,content_type=('text/html' if path.suffix=='.asp' else 'text/javascript')+'; charset=utf-8')
    r.fulfill(path=path,content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream')
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.getenv('CHROME'))
    for width in (1100,360):
        page=browser.new_page(viewport={'width':width,'height':820})
        page.set_default_timeout(3500)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.route('**/*',serve)
        for name in ['Advanced_Wireless2g_Content','Advanced_Wireless_Content','MiRouter']:
            page.goto('http://mock/'+name+'.asp')
            page.wait_for_timeout(2200 if '2g' in name else 400)
            print(width,name,errors,page.evaluate('document.documentElement.scrollWidth'),flush=True)
            if os.getenv('SCREEN'):
                page.screenshot(path=os.environ['SCREEN']+'/'+name+str(width)+'.png',full_page=True)
            assert not errors
            assert page.evaluate('document.documentElement.scrollWidth')==width
            assert 'Design by Trường' in page.inner_text('#logo')
            if width==360:
                page.click('#mrNav')
                assert page.is_visible('#mainMenu')
                page.click('#mrNav')
            if name!='MiRouter':
                assert page.is_visible('#applyButton')
                assert page.locator('form[name=form]').get_attribute('action')=='/start_apply.htm'
                assert page.locator('#tabMenu li').count()>=5
        page.click('#theme')
        assert page.evaluate("document.body.classList.contains('dark')")
        page.click('[data-tone="#8b5cf6"]')
        assert page.input_value('#mrColor')=='#8b5cf6'
        page.fill('#mrCode','#123456')
        page.press('#mrCode','Tab')
        page.reload()
        page.wait_for_function("document.getElementById('mrColor').value === '#123456'")
        page.click('#mrReset')
        assert page.input_value('#mrColor')=='#0088cc'
        for item in page.locator('details:not(#appearance) summary').all(): item.click()
        page.fill('#rules','192.168.2.5,6000,900')
        page.click('#make')
        assert 'mrqos' in page.input_value('#cmd')
        page.fill('#rules','192.168.2.5,6000,900;echo')
        page.click('#make')
        assert 'mrqos' not in page.input_value('#cmd')
        page.select_option('#dns',index=1)
        assert '1.1.1.1' in page.input_value('#conf')
        assert page.input_value('#cron')=='0 4 * * * /sbin/reboot'
        assert not errors,errors
        page.close()
    browser.close()
