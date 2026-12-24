#include <assert.h>
#include <string.h>
static unsigned long now;
static int mode=4, automatic=1, radio=1, up=1, connected=0, calls[2];
static const char *ssid="home";
static unsigned long uptime(void) { return now; }
static int get_mode_radio_wl(void) { return mode; }
static int get_mode_radio_rt(void) { return mode; }
static int get_apcli_sta_auto(int b) { return automatic; }
static const char *nvram_wlan_get(int b,const char *key) { return ssid; }
static int is_radio_on_wl(void) { return radio; }
static int is_radio_on_rt(void) { return radio; }
static int is_interface_up(const char *i) { return up; }
static int get_apcli_connected(const char *i) { return connected; }
static void reconnect_apcli(const char *i,int force) {
    assert(!force);
    calls[i[0]=='5']++;
}
#include "../src/recovery.h"
static void tick(unsigned long t) { now=t; mr_check_uplink(1,"5"); }
int main(void) {
    tick(0); assert(!calls[1]);
    tick(10); tick(20); assert(calls[1]==1);
    tick(30); connected=1; tick(40); connected=0; tick(50); tick(60);
    assert(calls[1]==2);
    tick(70); tick(120); assert(calls[1]==3);
    tick(130); assert(calls[1]==4);
    connected=1; tick(450); tick(700);
    connected=0; tick(710); assert(calls[1]==4);
    tick(720); assert(calls[1]==5);
    radio=0; tick(900); radio=1;
    automatic=0; tick(950); tick(990); automatic=1;
    up=0; tick(1000); tick(1040); up=1;
    ssid=""; tick(1050); tick(1090); ssid="home";
    mode=0; tick(1100); tick(1140); assert(calls[1]==5);
    mode=3; mr_check_uplink(0,"2"); tick(1160);
    now=1170; mr_check_uplink(0,"2");
    assert(calls[0]==1 && calls[1]==5);
    return 0;
}
