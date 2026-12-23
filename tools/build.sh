#!/usr/bin/env bash
set -euo pipefail
python3 tools/prepare.py work
python3 tools/test.py work
sh -n src/mrqos
python3 tests/qos.py
node --check src/theme.js
node --check src/classic.js
(cd work/trunk && bash build_firmware.sh)
imgs=(work/trunk/images/*.trx)
[[ ${#imgs[@]} == 1 && -s ${imgs[0]} ]]
mkdir -p out
python3 tools/verify.py "${imgs[0]}" > out/report.json
cat out/report.json
offset=$(python3 -c 'import json; print(json.load(open("out/report.json"))["rootfs"])')
unsquashfs -o "$offset" -d work/check "${imgs[0]}" www sbin/mrqos bin/tc usr/sbin/wg
test -x work/check/sbin/mrqos
test -x work/check/bin/tc
test -x work/check/usr/sbin/wg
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
cp "${imgs[0]}" out/MiRouter-Pro-1.0-MI-MINI-TEST.trx
cp work/trunk/.config out/build.config
git -C work rev-parse HEAD > out/upstream.txt
git rev-parse HEAD > out/overlay.txt
(cd out && sha256sum *.trx > SHA256SUMS && sha256sum -c SHA256SUMS)
