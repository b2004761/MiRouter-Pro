#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAX_LEN_OF_BSS_TABLE 2
typedef struct {int Rssi,Channel,AuthMode,WepStatus;} BSS_ENTRY;
static int choose(int weak,int strong,int auth)
{
    struct {int BssNr; BSS_ENTRY BssEntry[2];} tab={2,{{weak,36,auth,1},{strong,44,1,1}}},*pSsidBssTab=&tab;
    struct {struct {int Channel;} CommonCfg;} ad={{36}},*pAd=&ad;
#include "../src/prefer.h"
    return tab.BssEntry[1].Channel;
}
static char keys[100][64],vals[100][500];
static int count,now,up,restarts,commits;
static int index_of(const char *key){
    for(int i=0;i<count;i++)if(!strcmp(key,keys[i]))return i;
    assert(count<100);strcpy(keys[count],key);return count++;
}
static int nvram_set(const char *key,const char *value){strcpy(vals[index_of(key)],value);return 0;}
#define nvram_set_temp nvram_set
static char *nvram_safe_get(const char *key){return vals[index_of(key)];}
static void nvram_unset(const char *key){nvram_set(key,"");}
static int nvram_get_int(const char *key){return atoi(nvram_safe_get(key));}
static void nvram_set_int_temp(const char *key,int n){sprintf(vals[index_of(key)],"%d",n);}
static int nvram_wlan_get_int(int b,const char *key){return 4;}
static int uptime(void){return now;}
static int is_radio_on_wl(void){return 1;}
static int is_radio_on_rt(void){return 1;}
static int is_interface_up(const char *dev){return 1;}
static int get_apcli_connected(const char *dev){return up;}
static void nvram_commit(void){commits++;}
#define RCN_RESTART_WIFI5 5
#define RCN_RESTART_WIFI2 2
static void notify_rc(int band){restarts+=band;}
static void mr_check_uplink(int b,const char *iface){}
#include "../src/trial.h"
int main(void){
    assert(choose(-60,-56,1)==36 && choose(-74,-70,1)==44);
    assert(choose(-61,-55,1)==44 && choose(-60,-58,2)==44);
    nvram_set("wl_sta_ssid","previous");assert(mr_transfer(1,1));
    nvram_set("wl_sta_ssid","trial");nvram_set_int_temp("mr1_trial",90);
    now=80;mr_monitor(1,"test");assert(!restarts);
    now=90;mr_monitor(1,"test");assert(restarts==5 && commits==1);
    assert(!strcmp(nvram_safe_get("wl_sta_ssid"),"previous"));
    assert(!*nvram_safe_get("mr1_tmp4"));
    assert(mr_transfer(1,1));nvram_set_int_temp("mr1_trial",180);
    nvram_set("wl_sta_ssid","new");now=180;up=1;mr_monitor(1,"test");
    assert(!strcmp(nvram_safe_get("wl_sta_ssid"),"new") && commits==1);
    for(int n=0;n<40;n++)mr_event(1,3);
    int events=0;
    for(char *s=nvram_safe_get("mr1_log");*s;s++)if(*s==',')events++;
    assert(events==12);
    puts("channel preference, rollback and event ring passed");
}
