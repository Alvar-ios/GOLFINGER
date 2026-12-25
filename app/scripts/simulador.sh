#!/bin/bash
# Arranca la app en un simulador de iPhone y guarda capturas y la consola. Lo usa GitHub Actions (también vale en un Mac).
# Las capturas salen además en el registro, en base64 entre «<<<foto» y «foto>>>», para verlas sin bajar el artefacto.
APP="$1"; SAL="${2:-simulador}"; mkdir -p "$SAL"
lim() { local s=$1; shift; "$@" & local p=$!; ( sleep "$s"; kill -9 $p 2>/dev/null ) >/dev/null 2>&1 & local k=$!; wait $p; local r=$?; kill $k 2>/dev/null; return $r; }
NOMBRE="${SIMU:-iPhone 1[678] Pro}"
ud="$(NOMBRE="$NOMBRE" xcrun simctl list devices available -j | NOMBRE="$NOMBRE" python3 -c "
import json,sys,re,os
d=json.load(sys.stdin)['devices'];L=[(tuple(map(int,re.findall(r'\d+',k.split('iOS')[-1]))),q['name'],q['udid']) for k,v in d.items() if 'iOS' in k for q in v if re.fullmatch(os.environ['NOMBRE'],q['name'])]
L.sort();print(L[-1][2] if L else '')")"
[ -z "$ud" ] && { echo "no hay simulador"; xcrun simctl list devicetypes | grep -iE 'duo|ipad pro'; exit 1; }
echo "arranco $ud"; lim 60 xcrun simctl boot "$ud"; lim 200 xcrun simctl bootstatus "$ud" -b >/dev/null; echo "instalo"; lim 120 xcrun simctl install "$ud" "$APP"
echo "abro"; lim 60 xcrun simctl launch --stdout="$PWD/$SAL/consola.txt" --stderr="$PWD/$SAL/errores.txt" "$ud" com.golfinger.app
foto() { lim 60 xcrun simctl io "$ud" screenshot --type=png "$SAL/$1.png" >/dev/null 2>&1; [ -s "$SAL/$1.png" ] || return; sips -s format jpeg -s formatOptions 60 -Z 1100 "$SAL/$1.png" --out "$SAL/$1.jpg" >/dev/null 2>&1; echo "<<<foto $1"; base64 -i "$SAL/$1.jpg" | fold -w 4000; echo "foto>>>"; }
sleep 40; foto inicio
lim 30 xcrun simctl openurl "$ud" 'golfinger://x/?h=3'; sleep 25; foto enlace
lim 60 xcrun simctl shutdown "$ud"
grep -h "gapp\|rror" "$SAL"/*.txt | head -40; tail -20 "$SAL/consola.txt" | cut -c1-300; exit 0
