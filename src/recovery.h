/* Called only by the normal 10-second watchdog, never by the button timer.
 * Let native ApCli recovery run first. Never use WAN reachability as a proxy. */
static void mr_check_uplink(int band, const char *iface)
{
    static unsigned long due[2];
    static unsigned long healthy_since[2];
    static unsigned int delay[2];
    int mode = band ? get_mode_radio_wl() : get_mode_radio_rt();
    unsigned long now;

    if ((mode != 3 && mode != 4) || !get_apcli_sta_auto(band) ||
        !nvram_wlan_get(band, "sta_ssid")[0] ||
        !(band ? is_radio_on_wl() : is_radio_on_rt()) ||
        !is_interface_up(iface)) {
        due[band] = 0;
        healthy_since[band] = 0;
        delay[band] = 10;
        return;
    }
    now = uptime();
    if (get_apcli_connected(iface)) {
        if (!healthy_since[band]) healthy_since[band] = now;
        if (now - healthy_since[band] >= 30) {
            delay[band] = 10;
            due[band] = 0;
        }
        return;
    }
    if (healthy_since[band]) {
        healthy_since[band] = 0;
        if (due[band] < now + 10) due[band] = now + 10;
    }
    if (!delay[band]) delay[band] = 10;
    if (!due[band]) {
        due[band] = now + 10;
        return;
    }
    if (now < due[band])
        return;
    delay[band] = delay[band] >= 40 ? 60 : delay[band] * 2;
    due[band] = now + delay[band];
    /* force=0 leaves manual channel selection alone. */
    if (!get_apcli_connected(iface))
        reconnect_apcli(iface, 0);
}
