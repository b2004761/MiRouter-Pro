/* Two independent, volatile trials. No credentials in the event log. */
static const char *mr_settings[] = {
    "mode_x","channel","sta_auto","sta_wisp","sta_ssid","sta_auth_mode",
    "sta_crypto","sta_wpa_mode","sta_wpa_psk","wme","wme_no_ack",
    "HT_BW","HT_AutoBA","HT_BAWinSize",NULL
};
static int mr_transfer(int band, int operation)
{
    char key[48],tmp[24];
    int i;
    for (i=0;mr_settings[i];i++) {
        snprintf(key,sizeof(key),"%s_%s",band?"wl":"rt",mr_settings[i]);
        snprintf(tmp,sizeof(tmp),"mr%d_tmp%d",band,i);
        if (operation==1) {
            if (nvram_set_temp(tmp,nvram_safe_get(key))!=0) return 0;
        } else if (operation==2) {
            if (nvram_set(key,nvram_safe_get(tmp))!=0) return 0;
        } else nvram_unset(tmp);
    }
    return 1;
}
#ifdef MR_WEB
static void mr_begin(webs_t wp,int band)
{
    const char *pending=band?"mr1_trial":"mr0_trial";
    int old=nvram_wlan_get_int(band,"mode_x");
    int next=atoi(websGetVar(wp,band?"wl_mode_x":"rt_mode_x","0"));
    nvram_set_int_temp(pending,0);
    mr_transfer(band,0);
    if ((old==3||old==4) && (next==3||next==4) &&
        *nvram_wlan_get(band,"sta_ssid") && !strcmp(websGetVar(wp,"mr_back",""),"1")) {
        if (mr_transfer(band,1))
            nvram_set_int_temp(pending,uptime()+90);
        else mr_transfer(band,0);
    }
}
#else
static void mr_event(int band,int kind)
{
    char key[20],line[40],buf[400];
    const char *old;
    int n=0;
    snprintf(key,sizeof(key),"mr%d_log",band);
    old=nvram_safe_get(key);
    snprintf(line,sizeof(line),"%lu:%d,",(unsigned long)uptime(),kind);
    snprintf(buf,sizeof(buf),"%s%s",line,old);
    for (n=0,old=buf; *old;old++)
        if (*old==',' && ++n==12) {buf[old-buf+1]=0;break;}
    nvram_set_temp(key,buf);
}
static void mr_monitor(int band,const char *iface)
{
    static int prev[2]={-1,-1};
    static unsigned long since[2];
    static unsigned long trial[2];
    static unsigned int good[2],miss[2];
    const char *pending=band?"mr1_trial":"mr0_trial";
    const char *loss=band?"mr1_loss":"mr0_loss";
    int mode=nvram_wlan_get_int(band,"mode_x");
    int active=(mode==3||mode==4) && (band?is_radio_on_wl():is_radio_on_rt());
    int linked=active&&is_interface_up(iface)&&get_apcli_connected(iface);
    unsigned long now=uptime(),deadline=nvram_get_int(pending);
    if (trial[band]!=deadline) {
        trial[band]=deadline;
        good[band]=miss[band]=0;
    }
    /* A manual survey temporarily leaves the source channel. Do not
     * turn that into a loss event, competing reconnect or rollback. */
    if ((unsigned long)nvram_get_int(band?"mr1_survey":"mr0_survey")>now)
        return;
    if (deadline) {
        if (active && linked) {
            good[band]++;
            miss[band]=0;
        } else {
            good[band]=0;
            if (active) miss[band]++;
            else miss[band]=0;
        }
    }
    if (!active) {prev[band]=-1;since[band]=0;}
    if (active && prev[band]!=linked) {
        if (!linked) since[band]=now;
        if (linked && since[band]) {
            nvram_set_int_temp(loss,now-since[band]);
            since[band]=0;
        }
        mr_event(band,linked?1:2);
        prev[band]=linked;
    }
    if (deadline && (good[band]>=4 || (now>=deadline &&
        (!active || miss[band]>=3 || now>=deadline+30)))) {
        if ((unsigned long)nvram_get_int(pending)!=deadline) return;
        nvram_set_int_temp(pending,0);
        if (active && !linked) {
            if (mr_transfer(band,2)) {
                if (!nvram_get_int("nvram_manual")) nvram_commit();
                mr_event(band,4);
                notify_rc(band?RCN_RESTART_WIFI5:RCN_RESTART_WIFI2);
            } else mr_event(band,6);
            mr_transfer(band,0);
            return;
        }
        if (linked) mr_event(band,5);
        mr_transfer(band,0);
    }
    mr_check_uplink(band,iface);
}
#endif
