#!/bin/bash
# usage: make.sh setup | draft SLUG | render SLUG
set -euo pipefail
S="$(cd "$(dirname "$0")" && pwd)"; C="${CACHE:-$HOME/.studio}"; mkdir -p "$C"
export VOICE="$C/vits-piper-fr_FR-siwis-medium" PYTHONPATH="$S/engine" PYTHONDONTWRITEBYTECODE=1
if [ "$1" = setup ]; then
  pip install --break-system-packages -q piper-tts cairocffi soundfile opencv-python-headless scipy pillow numpy 2>&1 | grep -i error || true
  [ -f "$VOICE/fr_FR-siwis-medium.onnx" ] || curl -sfL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-fr_FR-siwis-medium.tar.bz2 | tar xj -C "$C"
  [ "$(fc-list | grep -c Lora-Variable)" -gt 0 ] && ls "$VOICE"/*.onnx; exit; fi
D="$S/stories/$2"; export WORK="$C/work/$2"; mkdir -p "$WORK"
if [ "$1" = draft ]; then python3 -W ignore "$S/engine/audio.py" "$D"; python3 "$S/engine/render.py" "$D" stills; ls "$WORK"/stills*; exit; fi
rm -f "$WORK"/sc*.mp4
python3 "$S/engine/render.py" "$D" 0 & a=$!; python3 "$S/engine/render.py" "$D" 1 & b=$!; wait $a; wait $b
(cd "$WORK"; for f in sc*.mp4; do echo "file $f"; done > l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart final.mp4)
python3 - "$WORK" <<'P'
import sys,json,subprocess as s,os
w=sys.argv[1];f=w+"/final.mp4";t=json.load(open(w+"/t.json"))["scenes"][-1][2]
p={x["codec_type"]:float(x["duration"]) for x in json.loads(s.check_output(["ffprobe","-v","error","-show_streams","-of","json",f]))["streams"]}
m=os.path.getsize(f)/1e6
assert abs(p["video"]-t)<.3 and abs(p["audio"]-t)<.3,p
assert 300<=t<=600,t
assert m<95,f"{m:.0f} MB is over the limit: re-encode with a higher crf"
print(f"CHECKS PASSED {t:.0f}s {m:.0f}MB {f}")
P
