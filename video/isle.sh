#!/usr/bin/env bash
# Tek projeyi üretir. Hata olursa bu proje durur, diğerleri devam eder.
set -e
p="$1"
TARZ=$(python -c "import json,sys;print(json.load(open(sys.argv[1]+'/senaryo.json')).get('tarz',''))" "$p")
if [ "$TARZ" = "remotion" ]; then
  # Shorts standardı (KURALLAR.md): kurgu Remotion ile elde yapılır; burada yalnız ses ve müzik üretilir.
  [ -f "$p/ses.mp3" ] || python video/tts.py "$p"
  [ -f "$p/muzik.mp3" ] || python video/muzik.py "$p"
  exit 0
fi
if [ "$TARZ" = "klip" ]; then
  python video/klip.py "$p"; python video/muzik.py "$p"; python video/klip_kurgu.py "$p"; exit 0
fi
python video/ai_foto.py "$p"
[ -f "$p/ses.mp3" ] || python video/tts.py "$p"
if [ "$TARZ" = "foto" ]; then
  python video/muzik.py "$p"
  python video/kurgu.py "$p"
  if python -c "import json,sys;sys.exit(0 if json.load(open(sys.argv[1]+'/senaryo.json')).get('kapak') else 1)" "$p"; then python video/kapak.py "$p"; fi
else
  python video/gorsel.py "$p"; python video/render.py "$p"
fi
