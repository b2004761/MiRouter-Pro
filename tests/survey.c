#include <assert.h>
#include <string.h>
#include <stdio.h>
static void copy_field(char *out, const char *line, int start, int width)
{
    memcpy(out, line + start, width);
    while (width && out[width-1]==' ') width--;
    out[width]=0;
}
#include "../src/survey.h"
int main(void)
{
    char line[256], auth[24], mode[10];
    int width, extra;
    char ssid[34];
    char rows[1024] = "\nCh SSID BSSID\n";
    char *cursor = rows, *end, *row;
    const char *modes[] = {"11a/n/ac","11a/n/ac","11a/n","11b/g/n"};
    for (int i=0; i<4; ++i)
        sprintf(rows+strlen(rows),"%-4d%-33s%-20s%-23s%-9s%-7s%-7s%-3s%s\n",
            i==3?6:36+i*4,"Home","00:11:22:33:44:55","WPA1PSKWPA2PSK/TKIPAES","82",
            modes[i]," NONE"," In",i%2?"@40 YES PIN ":"@80");
    strcat(rows,"44  incomplete");
    end=rows+strlen(rows);
    for (int i=0; i<4; ++i) {
        row=mr_scan_next(&cursor,end,ssid,&extra);
        assert(row);
        assert(mr_scan_width(row,cursor)==(i%2?40:80));
        assert(mr_scan_width(row,row+106)==0);
        assert(!extra && !strcmp(ssid,"Home"));
        mr_scan_fields(row,80,auth,mode);
        assert(!strcmp(auth,"WPA1PSKWPA2PSK/TKIPAES") && !strcmp(mode,modes[i]));
    }
    assert(!mr_scan_next(&cursor,end,ssid,&extra));
    /* Same padded layout as both bundled drivers, including short UTF-8
     * names, three-digit channels, full-length SSIDs and mixed PHY rows. */
    snprintf(rows,sizeof(rows),"%-4s%-67s%-20s%-23s%-9s%-7s%-7s%-3s\n",
             "149","0x4E68C3A0","aa:bb:cc:dd:ee:ff","WPA2PSK/AES","61","11a/n/ac"," NONE"," In@20");
    cursor=rows;
    row=mr_scan_next(&cursor,rows+strlen(rows),ssid,&extra);
    assert(row && extra==34 && !strcmp(ssid,"Nh\xc3\xa0"));
    assert(mr_scan_width(row+extra,cursor)==20);
    mr_scan_fields(row,80+extra,auth,mode);
    assert(!strcmp(mode,"11a/n/ac") && !strcmp(auth,"WPA2PSK/AES"));
    for (int n=1;n<=32;n++) {
        char encoded[67]="0x";
        for (int i=0;i<n;i++) strcat(encoded,"42");
        snprintf(rows,sizeof(rows),"%-4s%-67s%-20s%-23s%-9s%-7s%-7s%-3s\n",
                 "36",encoded,"00:11:22:33:44:55","WPA2PSK/AES","61","11a/n"," NONE"," In");
        cursor=rows;
        row=mr_scan_next(&cursor,rows+strlen(rows),ssid,&extra);
        assert(row && extra==34 && strlen(ssid)==n && strspn(ssid,"B")==n);
    }
    for (int n=16;n<=32;n++) {
        strcpy(rows,"149 0x");
        for (int i=0;i<n;i++) strcat(rows,"41");
        sprintf(rows+strlen(rows),"%-20s%-23s%-9s%-7s%-7s%-3s\n",
            "ab:11:22:33:44:55","WPA2PSK/AES","82","11a/n/ac"," NONE"," In");
        cursor=rows;
        row=mr_scan_next(&cursor,rows+strlen(rows),ssid,&extra);
        assert(row && strlen(ssid)==n && strspn(ssid,"A")==n);
        mr_scan_fields(row,80+extra,auth,mode);
        assert(!strcmp(auth,"WPA2PSK/AES") && !strcmp(mode,"11a/n/ac"));
    }
    for (width=33; width<=66; width+=33) {
        snprintf(line,sizeof(line),"%-4s%-*s%-20s%-23s%-9s%-9s%-7s%-3s",
            "36",width,"Home","00:11:22:33:44:55","WPA2PSK/AES","82","11a/n/ac","NONE","In");
        mr_scan_fields(line,strlen(line)-28,auth,mode);
        assert(!strcmp(auth,"WPA2PSK/AES") && !strcmp(mode,"11a/n/ac"));
        line[strlen(line)-51]='"';
        mr_scan_fields(line,strlen(line)-28,auth,mode);
        assert(!auth[0]);
    }
    return 0;
}
