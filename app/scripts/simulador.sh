#!/bin/bash
# Arranca la app en simuladores de iPhone y guarda capturas y la consola. Lo usa GitHub Actions (también vale en un Mac).
APP="$1"; SAL="${2:-simulador}"; mkdir -p "$SAL"
elige() { xcrun simctl list devices available -j | python3 -c "
import json,sys,re
d=json.load(sys.stdin)['devices'];L=[(tuple(map(int,re.findall(r'\d+',k.split('iOS')[-1]))),q['name'],q['udid']) for k,v in d.items() if 'iOS' in k for q in v]
L=[q for q in L if re.fullmatch(sys.argv[1],q[1])];L.sort();print(L[-1][2] if L else '')" "$1"; }
for par in 'max:iPhone 1[678] Pro Max' 'medio:iPhone 1[678] Pro'; do
  n="${par%%:*}"; ud="$(elige "${par#*:}")"; [ -z "$ud" ] && continue
  xcrun simctl boot "$ud"; xcrun simctl bootstatus "$ud" -b >/dev/null
  xcrun simctl install "$ud" "$APP"
  ( xcrun simctl launch --console-pty "$ud" com.golfinger.app > "$SAL/consola-$n.txt" 2>&1 & )
  sleep 45; xcrun simctl io "$ud" screenshot --type=jpeg "$SAL/$n-1.jpg"
  xcrun simctl openurl "$ud" 'golfinger://x/?h=3'; sleep 30; xcrun simctl io "$ud" screenshot --type=jpeg "$SAL/$n-2.jpg"
  xcrun simctl shutdown "$ud"
done
grep -h "gapp\|rror" "$SAL"/consola-*.txt | head -40
