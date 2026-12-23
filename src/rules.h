/* Input is a list of canonical IPv4,down,up tuples separated by spaces. */
static int mr_valid_rules(const char *s)
{
    unsigned int seen[32], count = 0;
    if (strlen(s) > 959) return 0;
    while (*s) {
        unsigned int i, ip = 0;
        if (count == 32) return 0;
        for (i = 0; i < 6; ++i) {
            unsigned int n = 0;
            if (*s < '0' || *s > '9') return 0;
            if (*s == '0' && s[1] >= '0' && s[1] <= '9') return 0;
            while (*s >= '0' && *s <= '9') {
                n = n * 10 + (*s++ - '0');
                if (n > 100000) return 0;
            }
            if (i < 4) {
                if (n > 255 || (i == 3 && (n == 0 || n == 255))) return 0;
                ip = (ip << 8) | n;
            } else if (n < 64) return 0;
            if (i < 5 && *s++ != (i < 3 ? '.' : ',')) return 0;
        }
        for (i = 0; i < count; ++i)
            if (seen[i] == ip) return 0;
        seen[count++] = ip;
        if (*s && (*s++ != ' ' || !*s)) return 0;
    }
    return 1;
}
