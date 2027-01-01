#!/bin/sh
# Optional repeat inventory from Arch proot. Direct output into a fresh folder.
set -eu
umask 077
p=/data/data/com.termux/files/usr
h=/data/data/com.termux/files/home
d=$(mktemp -d)
echo "$d"
{
    uname -m
    /system/bin/getprop ro.product.model
    /system/bin/getprop ro.soc.model
    grep -E 'MemTotal|MemAvailable|SwapTotal|SwapFree' /proc/meminfo
    ls -l "$h/guff/Qwen3-4B-Q4_K_M.gguf"
    ls "$p/bin" | grep -Ei 'llama|vulkan|glsl|shader|clang|cmake|spirv'
    ls "$p/lib" | grep -Ei 'ggml|vulkan|llama'
    "$p/bin/llama-cli" --version
    "$p/bin/llama-cli" --list-devices
} >"$d/inventory.txt" 2>&1
"$p/bin/vulkaninfo" >"$d/vulkan.txt" 2>&1
{
    "$p/bin/apt-cache" show llama-cpp-backend-vulkan
    grep -A8 '^Package: llama-cpp$' "$p/var/lib/dpkg/status"
} >"$d/dependencies.txt"
