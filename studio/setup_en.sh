#!/bin/bash
# Usage: bash studio/setup_en.sh WORKDIR - tools, English voices (Kokoro v1.0, Apache-2.0) and speech recogniser
set -e
mkdir -p "$1/v"; cd "$1"
pip install --break-system-packages -q cairocffi opencv-python-headless sherpa-onnx soundfile scipy numpy 2>&1 | grep -v WARN || true
G=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -e kok ] || { curl -sfL -o k.tbz $G/tts-models/kokoro-multi-lang-v1_0.tar.bz2; tar xjf k.tbz; mv kokoro-multi-lang-v1_0 kok; rm k.tbz; }
[ -e w ] || { curl -sfL -o w.tbz $G/asr-models/sherpa-onnx-whisper-small.tar.bz2; tar xjf w.tbz; mv sherpa-onnx-whisper-small w; rm w.tbz; }
fc-list | grep -qi poppins || echo "WARNING: Poppins font missing"
echo SETUP OK
