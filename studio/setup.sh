#!/bin/bash
# Usage: bash studio/setup.sh WORKDIR  - installs tools, downloads voices + speech recogniser into WORKDIR
set -e
mkdir -p "$1/v" "$1/voices"; cd "$1"
pip install --break-system-packages -q cairocffi opencv-python-headless piper-tts sherpa-onnx soundfile scipy numpy 2>&1 | grep -v WARN || true
G=https://github.com/k2-fsa/sherpa-onnx/releases/download
# old voices, only needed for the untouched samples
[ "$2" = regi ] && for v in imre anna berta; do
  [ -d voices/$v ] || { mkdir voices/$v; curl -sfL -o v.tbz $G/tts-models/vits-piper-hu_HU-$v-medium.tar.bz2; tar xjf v.tbz -C voices/$v; rm v.tbz; }
done
ls -d sherpa-onnx-supertonic-3* >/dev/null 2>&1 || { curl -sfL -o m.tbz $G/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2; tar xjf m.tbz; rm m.tbz; }
[ -d w ] || { curl -sfL -o w.tbz $G/asr-models/sherpa-onnx-whisper-small.tar.bz2; tar xjf w.tbz; mv sherpa-onnx-whisper-small w; rm w.tbz; }
fc-list | grep -qi poppins || echo "WARNING: Poppins font missing"
fc-list | grep -qi "comic relief" || echo "WARNING: Comic Relief font missing"
echo SETUP OK
