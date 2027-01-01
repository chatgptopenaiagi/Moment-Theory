#!/bin/sh
# Termux executable launched from the Arch environment. Weights supplied separately.
set -eu
umask 077
dir=$(mktemp -d /data/data/com.termux/files/usr/tmp/mt.XXXXXX)
echo "Private socket directory $dir"
echo "74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db  $1" | sha256sum -c -
cp "$1" "$dir/small.gguf"
cd "$dir"
exec llama-server -m "$dir/small.gguf" -ngl 0 --fit off -t 4 -c 2048 -np 1 -b 256 -ub 128 --no-webui --no-slots --no-cache-prompt -cram 0 --host "$dir/m.sock" --no-warmup
