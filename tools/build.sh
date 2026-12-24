#!/usr/bin/env bash
set -euo pipefail
variant=${1:-PRO}
python3 tools/prepare.py work "$variant"
python3 tools/localization.py work > work/translation.json
python3 tools/test.py work
sh -n src/mrqos
cc -Wall -Werror tests/rules.c -o work/rules-test
work/rules-test
cc -Wall -Werror tests/survey.c -o work/survey-test
work/survey-test
cc -Wall -Werror tests/recovery.c -o work/recovery-test
work/recovery-test
python3 tests/qos.py
sh -n src/mrdiag
cc -Wall -Werror tests/build11.c -o work/build11-test
work/build11-test
node --check src/theme.js
node --check src/history.js
node --check src/classic.js
(cd work/trunk && bash build_firmware)
imgs=(work/trunk/images/*.trx)
[[ ${#imgs[@]} == 1 && -s ${imgs[0]} ]]
mkdir -p out
python3 tools/verify.py "${imgs[0]}" > out/report.json
cat out/report.json
offset=$(python3 -c 'import json; print(json.load(open("out/report.json"))["rootfs"])')
unsquashfs -o "$offset" -d work/check "${imgs[0]}"
test -x work/check/sbin/mrqos
test -x work/check/bin/tc
test -x work/check/sbin/mrdiag
test -s work/check/www/mr-link.asp
test "$(grep -Fc 'strcpy(data, "SiteSurvey=");' work/trunk/user/httpd/ralink.c)" = 2
grep -aFq 'ApCliAutoConnect' work/check/sbin/rc
grep -Fq 'mrLastScan' work/check/www/Advanced_WMode_Content.asp
grep -Fq 'mrBoost' work/check/www/Advanced_WMode2g_Content.asp
grep -Fx 'CONFIG_MTD_STORE_PART_SIZ=0x40000' work/trunk/linux-3.4.x/.config
grep -Fx 'CONFIG_RT2880_FLASH_16M=y' work/trunk/linux-3.4.x/.config
if grep -q '^CONFIG_RALINK_MT7620_PLL600=y' work/trunk/linux-3.4.x/.config; then exit 1; fi
cp work/trunk/linux-3.4.x/.config out/kernel.config
grep -Fx 'CONFIG_RA_HW_NAT_BINDING_THRESHOLD=12' out/kernel.config
grep -Fx 'CONFIG_RA_HW_NAT_WIFI=y' out/kernel.config
for mod in rt2860v2_ap mt76x2_ap hw_nat sch_fq_codel; do
  find work/check/lib/modules -name "$mod.ko" | grep .
done
if [[ $variant == ADVANCED ]]; then find work/check -type f -name openvpn -perm /111 | grep .; fi
du -ak work/check | sort -rn > out/files-kib.txt
cp work/translation.json out/
git log -10 --oneline > out/changes.txt
grep -q 'mrTheme' work/check/www/state.js
grep -q mrClassic work/check/www/mr-2027.css
grep -q mrSidebar work/check/www/state.js
grep -q "Design by Trường" work/check/www/state.js
for band in Advanced_Wireless2g_Content Advanced_Wireless_Content; do
  grep -q "applyRule();" "work/check/www/$band.asp"
done
test -s work/check/www/mr-status.asp
grep -q 'mrHistory' work/check/www/MiRouter.asp
python3 - <<'PY'
import re,pathlib
web=pathlib.Path('work/check/www')
for page in re.findall(r'href="/([\w.-]+\.asp)',(web/'MiRouter.asp').read_text()):
    if not (web/page).is_file(): raise SystemExit('Missing: '+page)
PY
cp "${imgs[0]}" "out/MiRouter-Pro-2027-20210203-MI-MINI-$variant.trx"
cp work/trunk/.config out/build.config
git -C work rev-parse HEAD > out/upstream.txt
git rev-parse HEAD > out/overlay.txt
(cd out && sha256sum *.trx > SHA256SUMS && sha256sum -c SHA256SUMS)
