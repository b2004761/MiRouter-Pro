/* Fixed-width suffix shared by the legacy Ralink survey drivers.
 * pos points at Signal(%). Suppress unexpected characters in script output. */
static void mr_scan_fields(const char *line, int pos, char *security, char *mode)
{
    const char *allowed = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ./_+-()";
    copy_field(security, line, pos - 23, 23);
    copy_field(mode, line, pos + 9, 9);
    if (security[strspn(security, allowed)]) security[0] = 0;
    if (mode[strspn(mode, allowed)]) mode[0] = 0;
}
