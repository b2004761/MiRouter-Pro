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
python3 tests/qos.py
node --check src/theme.js
node --check src/history.js
node --check src/classic.js
(cd work/trunk && bash build_firmware.sh)
imgs=(work/trunk/images/*.trx)
[[ ${#imgs[@]} == 1 && -s ${imgs[0]} ]]
mkdir -p out
python3 tools/verify.py "${imgs[0]}" > out/report.json
cat out/report.json
offset=$(python3 -c 'import json; print(json.load(open("out/report.json"))["rootfs"])')
unsquashfs -o "$offset" -d work/check "${imgs[0]}"
test -x work/check/sbin/mrqos
test -x work/check/bin/tc
if [[ $variant != LITE ]]; then test -x work/check/usr/sbin/wg; fi
if [[ $variant == ADVANCED ]]; then find work/check -type f -name openvpn -perm /111 | grep .; fi
du -ak work/check | sort -rn > out/files-kib.txt
cp work/translation.json out/
git log -10 --oneline > out/changes.txt
test -s work/check/www/mr-theme.js
grep -q mrClassic work/check/www/bootstrap/css/main.css
grep -q mrSidebar work/check/www/state.js
grep -q "Design by Trường" work/check/www/state.js
for band in Advanced_Wireless2g_Content Advanced_Wireless_Content; do
  grep -q "applyRule();" "work/check/www/$band.asp"
done
test -s work/check/www/mr-status.asp
grep -q 'MiRouter Pro' work/check/www/MiRouter.asp
python3 - <<'PY'
import re,pathlib
web=pathlib.Path('work/check/www')
for page in re.findall(r'href="/([\w.-]+\.asp)',(web/'MiRouter.asp').read_text()):
    if not (web/page).is_file(): raise SystemExit('Missing: '+page)
PY
cp "${imgs[0]}" "out/MiRouter-Pro-V2.0-MI-MINI-$variant.trx"
cp work/trunk/.config out/build.config
git -C work rev-parse HEAD > out/upstream.txt
git rev-parse HEAD > out/overlay.txt
(cd out && sha256sum *.trx > SHA256SUMS && sha256sum -c SHA256SUMS)
