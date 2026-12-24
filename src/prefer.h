/* Candidates already match the saved network. Prefer staying on the
 * current channel if the signal is usable and within 5 dB of the best. */
if (pSsidBssTab->BssNr > 1 && pSsidBssTab->BssNr <= MAX_LEN_OF_BSS_TABLE) {
    int last = pSsidBssTab->BssNr-1, j;
    BSS_ENTRY *best = &pSsidBssTab->BssEntry[last];
    if (best->Channel != pAd->CommonCfg.Channel) {
        for (j=last-1;j>=0;j--) {
            BSS_ENTRY *item = &pSsidBssTab->BssEntry[j];
            unsigned int k;
            if (item->Rssi < -72 || item->Rssi+5 < best->Rssi) break;
            if (item->Channel != pAd->CommonCfg.Channel) continue;
            if (item->AuthMode!=best->AuthMode || item->WepStatus!=best->WepStatus) continue;
            for(k=0;k<sizeof(BSS_ENTRY);k++) {
                unsigned char tmp=((unsigned char *)best)[k];
                ((unsigned char *)best)[k]=((unsigned char *)item)[k];
                ((unsigned char *)item)[k]=tmp;
            }
            break;
        }
    }
}
