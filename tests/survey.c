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
    int width;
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
