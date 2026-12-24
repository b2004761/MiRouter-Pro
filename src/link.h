static unsigned long long mr_counter(const char *dev,const char *dir)
{
    char path[96];
    unsigned long long n=0;
    FILE *fp;
    snprintf(path,sizeof(path),"/sys/class/net/%s/statistics/%s_bytes",dev,dir);
    fp=fopen(path,"r");
    if (fp) { if (fscanf(fp,"%llu",&n)!=1) n=0; fclose(fp); }
    return n;
}
int ej_mr_link(int eid, webs_t wp,int argc,char **argv)
{
    int b,ip=-1,dns=-1,stamp=0,elapsed=0;
    char events[400];
    FILE *fp=fopen("/tmp/mr_diag","r");
    if(fp){
        if(fscanf(fp,"%d %d %d %d",&stamp,&ip,&dns,&elapsed)!=4)stamp=0;
        fclose(fp);
    }
    websWrite(wp,"{\"net\":%d,\"nat\":%d,\"module\":%d,\"diag\":[%d,%d,%d,%d],\"links\":[",
         nvram_get_int("link_internet"),nvram_get_int("hw_nat_mode"),
         access("/sys/module/hw_nat",F_OK)==0,stamp,ip,dns,elapsed);
    for(b=0;b<2;b++){
        const char *dev=b?IFNAME_5G_APCLI:IFNAME_2G_APCLI;
        const char *mainif=b?IFNAME_5G_MAIN:IFNAME_2G_MAIN;
        struct iwreq wrq;
        RT_802_11_MAC_ENTRY me;
        int mode=nvram_wlan_get_int(b,"mode_x"),rssi=0,rate=0,ch=0,up=0;
        int active=(mode==3||mode==4);
        memset(&wrq,0,sizeof(wrq));
        if(active)up=get_apcli_peer_connected(dev,&wrq);
        if(up && get_apcli_wds_entry(dev,&me)){
            int a=(signed char)me.AvgRssi0, d=(signed char)me.AvgRssi1;
            if(a<0)rssi=a;
            if(d<0 && (!rssi || d>rssi))rssi=d;
            rate=getRate(me.TxRate);
        }
        memset(&wrq,0,sizeof(wrq));
        if(active && wl_ioctl(mainif,SIOCGIWFREQ,&wrq)>=0){
            double f=iw_freq2float(&wrq.u.freq);
            if(f>0 && f<200)ch=(int)f;
            else if(f>=2412000000.0 && f<=2484000000.0)
                ch=f>2480000000.0?14:((int)(f/1000000.0)-2407)/5;
            else if(f>=5000000000.0 && f<5900000000.0)ch=((int)(f/1000000.0)-5000)/5;
        }
        snprintf(events,sizeof(events),"%s",nvram_safe_get(b?"mr1_log":"mr0_log"));
        events[strspn(events,"0123456789:,")]=0;
        websWrite(wp,"%s{\"active\":%d,\"up\":%d,\"ch\":%d,\"rssi\":%d,\"rate\":%d,\"rx\":%llu,\"tx\":%llu,\"loss\":%d,\"trial\":%d,\"log\":\"%s\"}",
          b?",":"",active,up,ch,rssi,rate,mr_counter(dev,"rx"),mr_counter(dev,"tx"),
          nvram_get_int(b?"mr1_loss":"mr0_loss"),nvram_get_int(b?"mr1_trial":"mr0_trial"),events);
    }
    return websWrite(wp,"]}");
}
