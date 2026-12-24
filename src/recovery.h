/* Called only by the normal 10-second watchdog, never by the button timer.
 * Let native ApCli recovery run first. Never use WAN reachability as a proxy. */
static void mr_check_uplink(int band, const char *iface)
{
    static unsigned long due[2];
    static unsigned int delay[2];
    int mode = band ? get_mode_radio_wl() : get_mode_radio_rt();
    unsigned long now;

    if ((mode != 3 && mode != 4) || !get_apcli_sta_auto(band) ||
        !nvram_wlan_get(band, "sta_ssid")[0] ||
        !(band ? is_radio_on_wl() : is_radio_on_rt()) ||
        !is_interface_up(iface) || get_apcli_connected(iface)) {
        due[band] = 0;
        delay[band] = 30;
        return;
    }
    now = uptime();
    if (!due[band]) {
        due[band] = now + 30;
        delay[band] = 30;
        return;
    }
    if (now < due[band])
        return;
    if (delay[band] < 120)
        delay[band] *= 2;
    due[band] = now + delay[band];
    /* force=0 leaves manual channel selection alone. */
    if (!get_apcli_connected(iface))
        reconnect_apcli(iface, 0);
}
