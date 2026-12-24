"""Build 11 integration. Only apply to the pinned MI-MINI sources."""
import re,shutil

def install(t,w,src,edit):
    rc=t/'user/rc'
    h=t/'user/httpd'
    web=h/'web_ex.c'
    radio=h/'ralink.c'
    wd=rc/'watchdog.c'
    for b in ('rt','wl'):
        page=w/('Advanced_WMode'+('2g' if b=='rt' else '')+'_Content.asp')
        edit(page,f'validate_string_ssid(document.form.{b}_sta_ssid)',f'mrValidSSID(document.form.{b}_sta_ssid)')
        edit(page,f'if(document.form.{b}_sta_auth_mode.value == "psk")'+'{',
             f"if(document.form.{b}_sta_auth_mode.selectedIndex<0){{alert('<#MR_UI_verify#>');return false;}}\n"
             f'        if(document.form.{b}_sta_auth_mode.value == "psk")'+'{')
        edit(page,'onKeyPress="return is_string(this,event);" style="float:left; width: 175px;"','style="float:left; width: 175px;"')
        for key in ('wme','wme_no_ack','HT_AutoBA','HT_BAWinSize'):
            name=b+'_'+key
            edit(page,f'name="{name}"',f'name="{name}" data-current=\'<% nvram_get_x("", "{name}"); %>\'')
        edit(page,'var issues={',"var issues={BUSY:'<#MR_UI_busy#>',")
    edit(w/'MiRouter.asp','<main class="mrTools">','<main class="mrTools">\n'+(src/'live.html').read_text())
    edit(w/'state.js','function mrSample(busy,ram){','function mrSample(busy,ram){\n if(window.mrPoll)mrPoll();')
    (w/'mr-link.asp').write_text('<% mr_link(); %>\n')
    with (w/'mr-2027.css').open('a') as f:
        f.write("""
#mrLive{padding:16px;background:#142c42;color:#f1f8ff;border-radius:10px;margin:0 0 16px;overflow-wrap:anywhere}
#mrLive h3{font-size:18px;color:white;margin:0 0 10px;line-height:1.3}
#mrLive select{width:auto;margin:0 8px 6px 0}
#mrLive p,#mrLive small{color:#d4e7f7;line-height:1.55}
#mrLive .btn{margin:4px 0;white-space:normal}
#mrLive summary{color:#83d9ff;cursor:pointer}
#mrLive canvas{background:#102337;margin:8px 0}
""")
    shutil.copy(src/'mrdiag',rc/'mrdiag')
    (rc/'mrdiag').chmod(0o755)
    edit(rc/'Makefile','romfs:\n','romfs:\n\t$(ROMFSINST) $(ROOTDIR)/user/rc/mrdiag /sbin/mrdiag\n')
    edit(rc/'rc.c','manual_wisp_reassoc();','''manual_wisp_reassoc();
        }
        else if (!strcmp(entry->d_name,"mr_rejoin1")) {
            reconnect_apcli(IFNAME_5G_APCLI,1);
        }
        else if (!strcmp(entry->d_name,"mr_rejoin0")) {
            reconnect_apcli(IFNAME_2G_APCLI,1);''')
    edit(wd,'static void\nwatchdog_on_timer(void)',(src/'trial.h').read_text()+'\nstatic void\nwatchdog_on_timer(void)')
    for band in ('0','1'):
        edit(wd,'mr_check_uplink('+band+',','mr_monitor('+band+',')
    edit(wd,'static void mr_check_uplink(', 'static void mr_event(int,int);\nstatic void mr_check_uplink(')
    edit(wd,'reconnect_apcli(iface, 0);','{ mr_event(band,3); reconnect_apcli(iface, 0); }')
    edit(web,'static int\nupdate_variables_ex(', '#define MR_WEB\n'+(src/'trial.h').read_text()+'''
extern int ej_mr_link(int,webs_t,int,char **);
static int
update_variables_ex(''')
    edit(web,'{ "wl_scan_5g", ej_wl_scan_5g}', '{ "mr_link", ej_mr_link},\n\t{ "wl_scan_5g", ej_wl_scan_5g}')
    token='action_mode = websGetVar(wp, "action_mode", "");'
    edit(web,token,token+'''
    if (!strcmp(action_mode,"mr_diag")) {
        doSystem("/sbin/mrdiag >/dev/null 2>&1 &");
        return 0;
    }
    if (!strcmp(action_mode,"mr_rejoin1") || !strcmp(action_mode,"mr_rejoin0")) {
        notify_rc(!strcmp(action_mode,"mr_rejoin1")?"mr_rejoin1":"mr_rejoin0");
        return 0;
    }
    if (!strcmp(action_mode," Apply ") || !strcmp(action_mode," Restart ")) {
        if (websGetVar(wp,"wl_mode_x",NULL)) mr_begin(wp,1);
        if (websGetVar(wp,"rt_mode_x",NULL)) mr_begin(wp,0);
    }''')
    with radio.open('a') as out:out.write('\n'+(src/'link.h').read_text()+'\n')
    txt=radio.read_text()
    for b in ('5g','2g'):
        start=txt.index('ej_wl_scan_'+b+'(')
        end=txt.index('\n}',start)
        block=txt[start:end]
        survey='"mr1_survey"' if b=='5g' else '"mr0_survey"'
        block=block.replace('sleep(5);','nvram_set_int_temp('+survey+', uptime()+18);\n\tsleep(5);')
        block=block.replace('sleep(5);','usleep(250000);')
        block=block.replace('dbg("errors in getting site survey result','nvram_set_int_temp('+survey+', 0);\n\t\tdbg("errors in getting site survey result')
        block=block.replace('retval += websWrite(wp, "[");','nvram_set_int_temp('+survey+', 0);\n    retval += websWrite(wp, "[");')
        block=re.sub(r'if \(!strlen\(ssid_str\)\)\s*strcpy\(ssid_str, "\?\?\?"\);','',block)
        block=block.replace('retval += websWrite(wp, "[");',r'''if (!wrq.u.data.length)
            return websWrite(wp, "[[\"\", \"\", \"\", \"\", \"BUSY\"]]");
    retval += websWrite(wp, "[");''')
        assert '???' not in block and 'usleep(250000)' in block and 'BUSY' in block
        txt=txt[:start]+block+txt[end:]
    radio.write_text(txt)
    for rel in ('rtpci/3.0.X.X/mt76x2','rtsoc/2.7.X.X/rt2860v2'):
        root=t/'proprietary/rt_wifi'/rel
        info=root/'common/cmm_info.c'
        data=info.read_bytes()
        # Carry the operating width, not just the AP's PHY capability.
        # Append before WPS so older consumers still see the original fields.
        marker=b'sprintf(msg+strlen(msg),"%-3s", " In");'
        assert data.count(marker)==1
        data=data.replace(marker,marker+b'''
        {
            int width=20;
            if (pBss->AddHtInfoLen && pBss->AddHtInfo.AddHtInfo.RecomWidth &&
                (pBss->AddHtInfo.AddHtInfo.ExtChanOffset==EXTCHA_ABOVE ||
                 pBss->AddHtInfo.AddHtInfo.ExtChanOffset==EXTCHA_BELOW))
                width=40;
#ifdef DOT11_VHT_AC
            if (pBss->vht_op_len && pBss->vht_op_ie.vht_op_info.ch_width==1)
                width=80;
#endif
            sprintf(msg+strlen(msg),"@%d",width);
        }''')
        data=data.replace(b'+max_len+48',b'+max_len+56').replace(b'(max_len+48)',b'(max_len+56)')
        pattern=rb'while \(\(ScanRunning\(pAdapter\) == TRUE\) && \(WaitCnt\+\+ < 200\)\)\s*OS_WAIT\(500\);'
        data,n=re.subn(pattern,b'''while (ScanRunning(pAdapter) && WaitCnt++ < 150)
        OS_WAIT(100);
    if (ScanRunning(pAdapter)) {
#ifdef CONFIG_STA_SUPPORT
        pAdapter->StaCfg.bSkipAutoScanConn = FALSE;
#endif
        wrq->u.data.length=0;
        os_free_mem(NULL,(PUCHAR)msg);
        return;
    }''',data)
        assert n==1
        info.write_bytes(data)
        ap=root/'ap/ap_apcli.c'
        sort=b'BssTableSortByRssi(pSsidBssTab, TRUE);'
        data=ap.read_bytes()
        sentinel=b'NdisZeroMemory(&pSsidBssTab->BssEntry[pSsidBssTab->BssNr], sizeof(BSS_ENTRY));'
        assert data.count(sentinel)==1
        data=data.replace(sentinel,b'if (pSsidBssTab->BssNr < MAX_LEN_OF_BSS_TABLE)\n\t\t'+sentinel)
        assert data.count(sort)==1
        pref=(src/'prefer.h').read_bytes()
        if rel.startswith('rtpci'):
            # A BSSID chosen automatically is only valid for this attempt.
            # Preserve the explicit BSSID from profile/iwpriv configuration.
            header=root/'include/rtmp.h'
            cfg=root/'ap/ap_cfg.c'
            decl=b'UCHAR CfgApCliBssid[MAC_ADDR_LEN];'
            clear=b'NdisZeroMemory(pAd->ApCfg.ApCliTab[ifIndex].CfgApCliBssid, MAC_ADDR_LEN);'
            assign=b'NdisCopyMemory(pAd->ApCfg.ApCliTab[ifIndex].CfgApCliBssid, Bssid, MAC_ADDR_LEN);'
            assert header.read_bytes().count(decl)==cfg.read_bytes().count(clear)==data.count(assign)==1
            header.write_bytes(header.read_bytes().replace(decl,decl+b'\n\tBOOLEAN mr_auto_bssid;'))
            cfg.write_bytes(cfg.read_bytes().replace(clear,clear+b'\n\tpAd->ApCfg.ApCliTab[ifIndex].mr_auto_bssid = FALSE;'))
            data=data.replace(assign,assign+b'\n\tpAd->ApCfg.ApCliTab[ifIndex].mr_auto_bssid = TRUE;')
            release=(src/'release_auto.h').read_bytes()
            for anchor in [sort,b'NdisZeroMemory(&pSsidBssTab->BssEntry[--pSsidBssTab->BssNr], sizeof(BSS_ENTRY));']:
                assert data.count(anchor)==1
                data=data.replace(anchor,release+b'\n\t'+anchor)
            pref=b'if (MAC_ADDR_EQUAL(pApCliEntry->CfgApCliBssid, ZERO_MAC_ADDR)) {\n'+pref+b'\n}'
        ap.write_bytes(data.replace(sort,sort+b'\n'+pref))
    for i,lang in enumerate(['VI','EN']):
        with (t/'user/www/dict'/(lang+'.footer')).open('a') as out:
            for line in (src/'build11.txt').read_text().splitlines():
                key,v,e=line.split('|')
                out.write('MR_UI_'+key+'='+(v,e)[i]+'\n')
