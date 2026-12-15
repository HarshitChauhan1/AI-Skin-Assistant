#!/usr/bin/env bash
# Launch the tutorial's own Gradio entry point from a personal Codespace.
set -euo pipefail
set +x
cd "$(dirname "$0")"
files=(main.py brain_of_the_doctor_groq.py voice_of_the_patient.py voice_of_the_doctor.py)
for f in "${files[@]}" pyproject.toml uv.lock; do
    if [[ ! -f "$f" ]]; then
        echo "Missing $f. Put start.sh beside main.py in your AIwithhassan/ai-skin-specialist fork." >&2
        exit 1
    fi
done
if [[ "${1:-}" == "--check" ]]; then
    echo "Found all required project files."
    exit 0
fi
echo "Setting up the original tutorial in a private Debian/Ubuntu Codespace."
if ! command -v ffmpeg >/dev/null || [[ ! -e /usr/include/portaudio.h ]]; then
    sudo apt-get update
    sudo apt-get install -y ffmpeg portaudio19-dev python3-dev build-essential
fi
if ! command -v uv >/dev/null; then
    if ! python3 -c 'import uv' >/dev/null 2>&1; then
        python3 -m pip install --user uv
    fi
    runuv=(python3 -m uv)
else
    runuv=(uv)
fi
"${runuv[@]}" sync --frozen --python 3.11
# The upstream app writes doctor_response.mp3 next to the source.
# Run a temporary copy so its output cannot replace the tracked sample in this fork.
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp "${files[@]}" "$work/"
py="$PWD/.venv/bin/python"
cd "$work"
export GRADIO_SERVER_PORT=7860 GRADIO_ANALYTICS_ENABLED=False
export GROQ_MODEL="${SKINBRIEF_MODEL:-qwen/qwen3.8-27b}"
export WHISPER_MODEL="${WHISPER_MODEL:-whisper-large-v3}"
export DEEPGRAM_TTS_MODEL="${DEEPGRAM_TTS_MODEL:-aura-2-thalia-en}"
if [[ -z "${GROQ_API_KEY:-}" ]]; then
    read -rsp "Groq API key (hidden): " GROQ_API_KEY
    echo
fi
if [[ -z "${DEEPGRAM_API_KEY:-}" ]]; then
    read -rsp "Deepgram API key (hidden): " DEEPGRAM_API_KEY
    echo
fi
if [[ -z "$GROQ_API_KEY" || -z "$DEEPGRAM_API_KEY" ]]; then
    echo "Both keys are required for the original app. For the one-key companion run python3 skinbrief.py instead."
    exit 1
fi
export GROQ_API_KEY DEEPGRAM_API_KEY
echo "Keep port 7860 private. Use fictional test inputs only. Stop with Ctrl+C."
"$py" main.py
