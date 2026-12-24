/* MT76x2 prints 11a/n/ac in a minimum-width 7 column. Use actual
 * newlines, including when WPS columns are present. Skip partial rows. */
static char *mr_scan_next(char **cursor, char *end)
{
    while (*cursor < end) {
        char *row = *cursor;
        char *nl = memchr(row, '\n', end - row);
        if (!nl) break;
        *cursor = nl + 1;
        if (nl - row >= 106 && row[0] >= '0' && row[0] <= '9' &&
            row[39] == ':' && row[42] == ':')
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
