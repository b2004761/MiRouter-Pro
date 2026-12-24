"""Render native Padavan ASP pages offline. Provide a www tree extracted from this build."""
import json, mimetypes, os, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
web=Path(sys.argv[1]).resolve()
def dictionary(code):
    return dict(s.split('=',1) for s in (web/(code+'.dict')).read_text().splitlines() if '=' in s)
labels=dictionary('VI')
nv=dict(hw_nat_mode='2',wan_dnsenable_x='1',x_DHCPClient='1',lan_ipaddr='192.168.2.1',lan_netmask='255.255.255.0',log_float_ui='0',sw_mode='1',wan_proto='dhcp',nvram_manual='0',firmver_sub='3.4.3.9 · MI-MINI')
for prefix in ('rt_','wl_'):
    nv.update({prefix+k:v for k,v in dict(radio_x='1',guest_enable='0',radio_date_x='1111111',radio_time_x='00002359',radio_time2_x='00002359',ssid='MiRouter_Pro',wpa_psk='demoOnly123',wpa_mode='2',auth_mode='psk',crypto='aes',country_code='GB',gmode='5' if prefix=='rt_' else '4',closed='0',channel='6' if prefix=='rt_' else '36',TxPower='100',wpa_gtk_rekey='3600',wep_x='0',HT_BW='1',ht_bw='1').items()})
status=dict(lavg='0.01 0.02 0.04',uptime=dict(days=0,hours=1,minutes=25),ram=dict(total=126724,free=95420,used=31304,buffers=3000,cached=4100),swap=dict(sw_total=0,sw_free=0),cpu=dict(busy=12,total=100,user=6,nice=0,system=6,idle=88,iowait=0,irq=0,sirq=0),wifi2=dict(state=1,guest=0),wifi5=dict(state=1,guest=0))
def hook(m):
    x=m[1].strip()
    args=re.findall('"([^"]*)"',x)
    if 'login_state_hook' in x: return 'function login_mac_str(){return "00:11:22:33:44:55"}'
    if 'firmware_caps_hook' in x:
        caps='support_ipv4_ppe support_5g_11ac support_5g_radio support_ipv6 support_storage support_usb found_app_ftpd found_app_smbd found_support_ipset'.split()
        names=set(re.findall(r'\b((?:support_|found_|board_)\w+)', ''.join((web/p).read_text() for p in ('state.js','general.js','wireless.js','wireless_2g.js','Advanced_Wireless_Content.asp','Advanced_WMode_Content.asp','Advanced_WMode2g_Content.asp','Advanced_WAN_Content.asp'))))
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
    if url.hostname=='mock' and url.path=='/mr-link.asp':
        link=dict(active=1,up=1,ch=36,rssi=-59,rate=433,rx=status['cpu']['total']*9000,tx=300,loss=20,trial=0,log='110:1,90:2,')
        return r.fulfill(body=json.dumps(dict(links=[link,link],net=1,nat=4,module=1,diag=[100,1,1,2])),content_type='application/json')
    if url.hostname=='mock' and url.path in ('/wds_aplist.asp','/wds_aplist_2g.asp'):
        channel=6 if '2g' in url.path else 36
        return r.fulfill(body='wds_aplist='+json.dumps([['Old','00:11:22:33:44:54',channel,30],['NhaTest','00:11:22:33:44:55',channel,82,'WPA2PSK/AES','11n']])+';',content_type='text/javascript')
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
    for width,height in [(360,800),(390,844),(412,915),(768,1024),(1366,768),(1920,1080)]:
        page=browser.new_page(viewport={'width':width,'height':height})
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
                band='rt' if '2g' in name else 'wl'
                value=page.input_value('[name='+band+'_HT_BW]')
                if band=='wl':
                    page.click('#mrBalanced')
                    assert page.input_value('[name=wl_HT_BW]')=='1'
                for button,expected in [('mrNarrow','0'),('mrWide','1' if band=='rt' else '2'),('mrOriginal',value)]:
                    page.click('#'+button)
                    assert page.evaluate("new FormData(document.form).get('"+band+"_HT_BW')")==expected
                    assert page.input_value('[name='+band+'_TxPower]')=='100'
        page.wait_for_function("mrHistory.length > 0",timeout=10000)
        page.wait_for_function("document.getElementById('mrSignal').textContent.includes('-59 dBm')")
        assert page.locator('#mrEvents li').count()==2
        page.click('#mrMark')
        assert 'Mbps' in page.inner_text('#mrBase')
        assert '%' in page.inner_text('#mrSample')
        page.select_option('#mrInterval','5')
        assert page.evaluate('mrInterval()')==5000
        page.select_option('#mrMode','black')
        assert page.evaluate("document.body.dataset.mrMode==='black'")
        page.select_option('#mrMode','classic')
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
        page.select_option('#dns',index=1)
        assert '1.1.1.1' in page.input_value('#conf')
        assert page.input_value('#cron')=='0 4 * * * /sbin/reboot'
        assert not errors,errors
        for suffix,prefix in [('2g','rt'),('','wl')]:
            page.goto('http://mock/Advanced_WMode'+suffix+'_Content.asp')
            assert page.locator('#logo').evaluate("el=>getComputedStyle(el).backgroundImage")=='none'
            assert page.locator('#tabMenu ul').evaluate("el=>new Set(Array.from(el.children,x=>x.offsetTop)).size==="+("2" if width<=600 else "1"))
            assert 'Tên WiFi nguồn' in page.locator('body').text_content()
            if os.getenv('SCREEN') and not suffix:
                page.screenshot(path=os.environ['SCREEN']+'/wifi27-'+str(width)+'.png',full_page=True)
            page.click('.mrAssist button')
            first=page.locator('#mrNetworks button').first
            assert 'WPA2PSK/AES' in first.inner_text()
            assert '11n' in first.inner_text()
            if not suffix:
                widths=page.evaluate("""()=>{
                    const test=(c,s,w,near=[])=>mrRecommend(
                      ['wifi','src',c,s,'WPA2PSK/AES','11a/n/ac',w],
                      near.map((x,i)=>['wifi','ap'+i,x,71,'','11a/n/ac',20]),false).width;
                    return [test(36,85,80),test(149,80,80),test(44,80,20),
                      test(36,90,40),test(36,35,80),test(165,90,80),
                      test(36,90,80,[44,44,48,48]),test(149,85,80,[36]),
                      test(36,82,80,[36,36,40,40]),test(132,83,80)];
                }""")
                assert widths==[2,2,0,1,0,0,1,2,0,1],widths
            page.evaluate("mrSurvey('3')")
            assert page.evaluate("!mrScanning && mrLastScan>0")
            assert page.is_hidden('#mrSame')
            page.evaluate("mrSurvey('4')")
            assert page.evaluate("!mrScanning")
            assert page.is_checked('#mrSeek')
            assert page.is_checked('#mrBoost')
            page.uncheck('#mrBoost')
            assert page.evaluate("p=>!new FormData(document.form).has(p+'_wme')",prefix)
            page.check('#mrBoost')
            page.uncheck('#mrSeek')
            assert page.input_value('[name='+prefix+'_sta_auto]')=='0'
            page.check('#mrSeek')
            assert page.is_checked('[name=auto_seek_fake]')
            assert page.input_value('[name='+prefix+'_sta_auto]')=='1'
            page.evaluate("""p=>{
                document.form[p+'_sta_auth_mode'].selectedIndex=1;
                change_sta_auth_mode(1);
                wds_aplist[1][4]='WPA1PSKWPA2PSK/TKIPAES';
            }""",prefix)
            first.click()
            assert page.input_value('[name='+prefix+'_sta_crypto]')=='aes'
            assert page.input_value('[name='+prefix+'_sta_wpa_mode]')=='2'
            page.check('#mrAdapt')
            assert page.evaluate("p=>new FormData(document.form).get(p+'_HT_BW')",prefix)=='1'
            page.fill('[name='+prefix+'_sta_wpa_psk]','example1234')
            page.evaluate('setClientIP(0)')
            assert page.input_value('[name='+prefix+'_sta_wpa_psk]')==''
            assert page.evaluate("p=>document.form[p+'_sta_auth_mode'].selectedIndex",prefix)==-1
            page.evaluate("wds_aplist[0][0]='';setClientIP(0)")
            assert page.input_value('[name='+prefix+'_sta_ssid]')==''
            assert page.evaluate("mrValidSSID({value:'Nhà của tôi'})")
            page.evaluate("wds_aplist[1][4]='WPA2PSK/AES';setClientIP(1)")
            page.fill('[name='+prefix+'_sta_wpa_psk]','demoOnly123')
            assert page.input_value('[name='+prefix+'_sta_ssid]')=='NhaTest'
            assert page.input_value('[name='+prefix+'_mode_x]')=='4'
            assert page.evaluate('document.documentElement.scrollWidth')==width
            assert not errors,errors
            page.evaluate('document.form.submit=function(){window.sent=Object.fromEntries(new FormData(this))};applyRule()')
            assert page.evaluate('window.sent.action_mode')==' Apply '
            assert page.evaluate('window.sent.'+prefix+'_sta_ssid')=='NhaTest'
            page.fill('[name='+prefix+'_sta_ssid]','Nhà của tôi')
            page.fill('[name='+prefix+'_sta_wpa_psk]','demoOnly123')
            page.evaluate('applyRule()')
            assert page.evaluate('window.sent.'+prefix+'_sta_ssid')=='Nhà của tôi'
            assert page.evaluate('window.sent.'+prefix+'_sta_crypto')=='aes'
            assert page.evaluate('window.sent.'+prefix+'_sta_wpa_mode')=='2'
            assert page.evaluate('window.sent.'+prefix+'_sta_auto')=='1'
            for field,value in [('wme','1'),('HT_AutoBA','1'),('HT_BAWinSize','64'),('wme_no_ack','off')]:
                assert page.evaluate('window.sent.'+prefix+'_'+field)==value
            for code,description in [('OFF','đang tắt'),('START','Không khởi động'),('READ','driver'),('','Không thấy mạng')]:
                page.evaluate("code=>{wds_aplist=[['','','','',code]];mrNetworks()}",code)
                assert description in page.inner_text('#mrScanStatus')
            page.evaluate("mrBusy(true);mrSurvey('3')")
            assert page.input_value('[name='+prefix+'_mode_x]')=='4'
            assert page.locator('.mrAssist button').first.is_disabled()
            page.evaluate('mrBusy(false)')
        page.goto('http://mock/Advanced_WAN_Content.asp')
        page.select_option('[aria-label="Nhà cung cấp DNS"]',label='Quad9')
        assert page.input_value('[name=wan_dns1_x]')=='9.9.9.9'
        page.fill('#mrRows','192.168.2.5,6000,900')
        assert page.evaluate('mrValidate()')
        assert page.evaluate("new FormData(document.form).get('mr_rules')")=='192.168.2.5,6000,900'
        page.click('#mrFast')
        assert page.evaluate('mrValidate()')
        assert page.evaluate("new FormData(document.form).get('hw_nat_mode')")=='4'
        assert page.evaluate("new FormData(document.form).get('mr_paused')")=='1'
        assert page.input_value('#mrRows')=='192.168.2.5,6000,900'
        page.click('#mrLimit')
        assert page.input_value('[name=hw_nat_mode]')=='2'
        assert page.input_value('[name=mr_paused]')=='0'
        page.fill('#mrRows','192.168.2.5,6000,900;echo')
        assert not page.evaluate('mrValidate()')
        assert not errors,errors
        assert page.evaluate('document.documentElement.scrollWidth')==width
        print(width,'WAN and APCLI passed',flush=True)
        page.close()
    labels=dictionary('EN')
    page=browser.new_page(viewport={'width':390,'height':844})
    page.route('**/*',serve)
    errors=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    for name,token in [('MiRouter','Appearance and personalization'),('Advanced_WAN_Content','Prioritize speed'),
                       ('Advanced_WMode_Content','Receive and repeat'),('Advanced_WMode2g_Content','Receive and repeat'),
                       ('Advanced_Wireless_Content','Balanced 20/40 MHz')]:
        page.goto('http://mock/'+name+'.asp')
        assert token in page.locator('body').text_content(),name
        if 'WMode' in name:
            page.click('.mrAssist button')
            page.locator('#mrNetworks button').first.click()
            assert 'AES selected' in page.inner_text('#mrScanStatus')
            page.select_option('[name$="_mode_x"]',value='3')
            assert page.is_hidden('#mrSame')
        assert not errors,errors
    print('English WebUI passed')
    browser.close()
