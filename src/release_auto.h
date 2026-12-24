if (pApCliEntry->mr_auto_bssid) {
    NdisZeroMemory(pApCliEntry->CfgApCliBssid, MAC_ADDR_LEN);
    pApCliEntry->mr_auto_bssid = FALSE;
}
