#!/usr/bin/env bash
# Compone el video general del equipo: portada + demo (menú, créditos con foto,
# partida y final) + cierre. Requiere docs/video/demo-v1.0.0.mp4.
set -euo pipefail
cd "$(dirname "$0")/.."
FONT="assets/fonts/PressStart2P-Regular.ttf"
DEMO="${1:-docs/video/demo-v1.0.0.mp4}"
OUT="${2:-docs/video/equipo-v1.0.0.mp4}"

if [ ! -f "$DEMO" ]; then
  echo "Falta $DEMO; ejecuta primero ./tools/record_video.sh" >&2
  exit 1
fi

# --- Portada (6 s) con foto del integrante --------------------------------
ffmpeg -y -loglevel error \
  -f lavfi -i "color=c=0x12141c:s=960x540:d=6" \
  -loop 1 -t 6 -i assets/images/integrante.png \
  -f lavfi -t 6 -i "anullsrc=r=44100:cl=stereo" \
  -filter_complex "\
[1:v]scale=180:240,format=rgba[photo];\
[0:v][photo]overlay=742:150:shortest=1,\
drawbox=x=738:y=146:w=188:h=248:color=0xf2c14e:t=3,\
drawtext=fontfile=${FONT}:text='LA LLAVE':x=(w-text_w)/2-190:y=120:fontsize=34:fontcolor=0xf2c14e,\
drawtext=fontfile=${FONT}:text='DEL LABERINTO':x=(w-text_w)/2-190:y=166:fontsize=22:fontcolor=0xf4f1e6,\
drawtext=fontfile=${FONT}:text='v1.0.0  -  ACTIVIDAD 3':x=(w-text_w)/2-190:y=230:fontsize=14:fontcolor=0xf2c14e,\
drawtext=fontfile=${FONT}:text='LIBERACION Y DISTRIBUCION':x=(w-text_w)/2-190:y=258:fontsize=11:fontcolor=0x9aa0b5,\
drawtext=fontfile=${FONT}:text='Diego Alejandro Franco Partida':x=(w-text_w)/2-190:y=320:fontsize=11:fontcolor=0xf4f1e6,\
drawtext=fontfile=${FONT}:text='Portafolio de evidencias - diciembre 2026':x=(w-text_w)/2-190:y=346:fontsize=8:fontcolor=0x9aa0b5[v]" \
  -map "[v]" -map 2:a -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -shortest build/intro.mp4

# --- Cierre (4 s) ----------------------------------------------------------
ffmpeg -y -loglevel error \
  -f lavfi -i "color=c=0x12141c:s=960x540:d=4" \
  -f lavfi -t 4 -i "anullsrc=r=44100:cl=stereo" \
  -vf "\
drawtext=fontfile=${FONT}:text='GRACIAS':x=(w-text_w)/2:y=190:fontsize=32:fontcolor=0xf2c14e,\
drawtext=fontfile=${FONT}:text='github.com/diegouth/juego2':x=(w-text_w)/2:y=270:fontsize=13:fontcolor=0xf4f1e6,\
drawtext=fontfile=${FONT}:text='Release v1.0.0 - APK + Web':x=(w-text_w)/2:y=304:fontsize=11:fontcolor=0x9aa0b5" \
  -map 0:v -map 1:a -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -shortest build/outro.mp4

# --- Unión portada + demo + cierre ----------------------------------------
ffmpeg -y -loglevel error -i build/intro.mp4 -i "$DEMO" -i build/outro.mp4 \
  -filter_complex "\
[0:v]fps=30,scale=960:540,setsar=1[v0];[0:a]aresample=44100[a0];\
[1:v]fps=30,scale=960:540,setsar=1[v1];[1:a]aresample=44100[a1];\
[2:v]fps=30,scale=960:540,setsar=1[v2];[2:a]aresample=44100[a2];\
[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -movflags +faststart "$OUT"
rm -f build/intro.mp4 build/outro.mp4
echo "video general: $OUT ($(du -h "$OUT" | cut -f1))"
