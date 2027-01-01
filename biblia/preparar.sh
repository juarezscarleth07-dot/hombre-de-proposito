#!/bin/bash
# Instala voz, transcriptor y tipografia. Ejecutar una vez por sesion.
set -e; export DL=${DL:-/home/claude/dl}; mkdir -p $DL ~/.fonts
pip install --break-system-packages -q sherpa-onnx pycairo cairocffi soundfile scipy numpy opencv-python-headless 2>&1 | tail -1 || true
cp "$(dirname "$0")/LilitaOne-Regular.ttf" ~/.fonts/; fc-cache -f
R=https://github.com/k2-fsa/sherpa-onnx/releases/download; cd $DL
[ -d sherpa-onnx-supertonic-3-tts-int8-2026-05-11 ] || curl -fsSL $R/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj
[ -d sherpa-onnx-whisper-small ] || curl -fsSL $R/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj
python3 -c "import sherpa_onnx,cairocffi,cv2,soundfile,scipy;print('listo')"; fc-list | grep -c -iE "lilita|Poppins-Bold.ttf"
