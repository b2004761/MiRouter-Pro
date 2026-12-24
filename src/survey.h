/* MT76x2 prints 11a/n/ac in a minimum-width 7 column. Use actual
 * newlines, including when WPS columns are present. Skip partial rows. */
static int mr_hex(unsigned char c)
{
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}

static int mr_scan_width(const char *row, const char *end)
{
    int pos;
    if (end-row < 110) return 0;
    pos = 106 + (memcmp(row+89,"11a/n/ac",8)==0);
    if (end-row < pos+4 || row[pos]!='@' || row[pos+2]!='0') return 0;
    switch (row[pos+1]) {
    case '2': return 20;
    case '4': return 40;
    case '8': return 80;
    default: return 0;
    }
}

/* Driver may expand a non-ASCII SSID to 0x plus up to 64 hex digits.
 * Only decode when expansion beyond the normal column is unambiguous. */
static char *mr_scan_next(char **cursor, char *end, char *ssid, int *extra)
{
    while (*cursor < end) {
        char *row = *cursor;
        char *nl = memchr(row, '\n', end - row);
        if (!nl) break;
        *cursor = nl + 1;
        if (nl - row < 106 || row[0] < '0' || row[0] > '9') continue;
        *extra = 0;
        if (nl-row>=140 && row[4]=='0' && row[5]=='x' && row[73]==':' && row[76]==':' && row[39]!=':') {
            int i, n;
            for (n=0; n<64 && mr_hex(row[6+n])>=0; n++) {}
            if (!n || (n&1) || row[6+n]!=' ') continue;
            *extra=34;
            for (i=0; i<n; i+=2)
                ssid[i/2]=(mr_hex(row[6+i])<<4) | mr_hex(row[7+i]);
            ssid[n/2]=0;
        } else if (row[4]=='0' && row[5]=='x' && row[39]!=':') {
            int i, n;
            for (n=0; n<66 && mr_hex(row[6+n])>=0; n++) {}
            /* The first two MAC digits also look like hex. */
            n-=2;
            if (n<32 || (n&1)) continue;
            *extra=n+2-33;
            for (i=0; i<n; i+=2)
                ssid[i/2]=(mr_hex(row[6+i])<<4) | mr_hex(row[7+i]);
            ssid[n/2]=0;
        } else {
            copy_field(ssid,row,4,33);
        }
        if (nl-row >= 106+*extra && row[39+*extra]==':' && row[42+*extra]==':')
            return row;
    }
    return NULL;
}

static void mr_scan_fields(const char *line, int pos, char *security, char *mode)
{
    const char *allowed = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ./_+-()";
    copy_field(security, line, pos - 23, 23);
    copy_field(mode, line, pos + 9, !memcmp(line + pos + 9, "11a/n/ac", 8) ? 8 : 7);
    if (security[strspn(security, allowed)]) security[0] = 0;
    if (mode[strspn(mode, allowed)]) mode[0] = 0;
}
