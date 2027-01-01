#!/bin/sh
# Explicit, per-process opt-in. No package installation or shell profile edits.
set -eu
umask 077
p=/data/data/com.termux/files/usr
h=/data/data/com.termux/files/home
dir=$h/.local/share/moment-theory/v11-1.3.0
lib=$dir/libggml-vulkan.so
grep -A8 '^Package: llama-cpp$' "$p/var/lib/dpkg/status" | grep -qx 'Version: 1.3.0' ||
    { echo 'Expected Termux llama-cpp 1.3.0' >&2; exit 1; }
if [ ! -f "$lib" ]; then
    tmp=$(mktemp -d "$p/tmp/mide.XXXXXX")
    trap 'rm -rf "$tmp"' EXIT
    url=https://mirrors.cbrx.io/apt/termux/termux-main/pool/main/l/llama-cpp-backend-vulkan/llama-cpp-backend-vulkan_1.3.0_aarch64.deb
    curl -fsSL --max-time 60 "$url" -o "$tmp/plugin.deb"
    echo "b3f18e6806eb829d3bdbf8438356ec9afc854194eafd6cee88ab5ed36fa40518  $tmp/plugin.deb" | sha256sum -c - >&2
    "$p/bin/dpkg-deb" -x "$tmp/plugin.deb" "$tmp/out"
    mkdir -p "$dir"
    cp "$tmp/out$p/lib/libggml-vulkan.so" "$lib"
    rm -rf "$tmp"
    trap - EXIT
fi
echo "a356e54ab890662a20354124f034465f49eeac0ea40c0dcdfb884eac20843d77  $lib" | sha256sum -c - >&2
export GGML_BACKEND_PATH="$lib"
if [ "$#" = 0 ]; then
    exec "$p/bin/llama-completion" --list-devices
fi
exec "$p/bin/llama-completion" -m "$h/guff/Qwen3-4B-Q4_K_M.gguf" -t 4 -c 4096 -ngl 4 --no-repack -b 64 -ub 64 --fit off "$@"
