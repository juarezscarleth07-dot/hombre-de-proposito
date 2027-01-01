#!/bin/bash
# Una vez por sesion: voz, transcriptor, tipografia y three.js
set -e; cd "$(dirname "$0")"; export DL=${DL:-/home/claude/dl}; mkdir -p $DL ~/.fonts
pip install --break-system-packages -q sherpa-onnx soundfile scipy numpy 2>&1 | tail -1 || true
cp Poppins-*.ttf ~/.fonts/; fc-cache -f; npm i --silent --no-fund --no-audit
R=https://github.com/k2-fsa/sherpa-onnx/releases/download; cd $DL
[ -d sherpa-onnx-supertonic-3-tts-int8-2026-05-11 ] || curl -fsSL $R/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj
[ -d sherpa-onnx-whisper-small ] || curl -fsSL $R/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj
which montage ffmpeg >/dev/null; echo listo
