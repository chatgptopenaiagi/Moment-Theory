# MIDE-REAL-001 · Vivo trial notes

[Prior plan and amendment](PROTOCOL.md) · [Device revision ledger](../device-history.json) · [Measurements](summary.json) · [Clock ledger](timing.json)

## Evidence chain

Read [inventory](raw/inventory.txt), [Vulkan query](raw/vulkan.txt), [package metadata](raw/dependencies.txt), [ranking](raw/priority.json), [failed load](raw/discovery.txt), [corrected path](raw/recovery.txt) and [first offload](raw/gpu4-2.log) in sequence. Only the phone model identifier V2450 and SoC MT6835 were directly retrieved. The retail name comes from the founder. Android ARM64 executables ran via /system/bin/linker64 from an Arch proot session with access to Termux. This tests the native Termux ABI through Arch. It establishes neither native glibc Vulkan access nor operation inside Debian. Debian 13.8 was identified by its rootfs. Its local vulkaninfo was absent. No nested guest was launched.

|Dependency|Observation and decision|
|---|---|
|Driver and loader|Mali-G57 MC2, API 1.3.219, driver 38.1.0. Instance version differs from physical API. Termux loader points to /system/lib64/libvulkan.so.|
|Compute and storage|Compute-capable queue, FP16 feature and 16-bit storage extension enumerated. This does not identify which precision every kernel used. One integrated heap of 7.42 GiB, host-visible types. The heap size cannot be added to physical RAM.|
|Build tools|Termux clang and CMake present. No glslc or glslangValidator found in that bin directory, no Vulkan headers in its standard include directory. A source route would need matching Android toolchain, headers, loader linkage, shader compiler and GGML_VULKAN enabled at configure time. No local build was necessary.|
|Backend|llama-cpp 1.3.0 lacked registered devices. Matching packaged libggml-vulkan.so depends on ggml-base, Vulkan, C++ runtime and system libraries. Successful registration verifies this load path. VK_EXT_debug_utils warning was nonfatal.|
|Execution|Use the same existing 2,497,280,256-byte GGUF. Model metadata says Qwen3 4B Instruct Awq. Count offload plus nonzero device buffers and successful timed decoding as operational evidence. No external GPU instruction trace.|
|Memory and heat|Sample process RSS and VmSwap every roughly 0.5 s, with extra samples on output. Samples can miss peaks, RSS includes mappings. Device buffer sizes are backend accounting. Thermal and battery temperature paths denied access. No calibrated power measurement.|

## Run without changing installed llama.cpp

From the project root on this same device, run the following through the Arch shell. The opt-in launcher keeps a checksum-checked module in the Termux user's private .local/share/moment-theory/v11-1.3.0 directory. The initial experiment instead used a temporary path. The module is never registered globally. Running the installed launcher directly preserves the original CPU configuration.

```sh
sh v11/real/activate.sh
sh v11/real/activate.sh -p 'List the integers from 1 to 20.' -n 32 --seed 42 --temp 0 --no-display-prompt --no-conversation --no-warmup --perf -lv 4
```

For fresh measurements select a new output directory. Do not overwrite retained evidence. The archived pilot used the earlier defaults recorded in its command array. The paired harness uses the subsequent amendment.

```sh
h=/data/data/com.termux/files/home
export MODEL=$h/guff/Qwen3-4B-Q4_K_M.gguf
export PLUGIN=$h/.local/share/moment-theory/v11-1.3.0/libggml-vulkan.so
export OUT=$(mktemp -d)
python3 v11/real/bench.py cpu-2 gpu4-2 gpu4-3 cpu-3 cpu-4 gpu4-4
```

Prompt processing and decode come from llama-completion logs. The load field is the runtime's own counter with warmup disabled and may include prompt work. Do not add it to the other fields. First stdout includes startup and buffering and is only a TTFT proxy. The command passes seed 42. The greedy sampler reports 4294967295 internally. Inspect actual outputs before assuming identical token paths. No instruction-following quality benchmark was performed.

## Economics and measurement limits

The initial ranking used four ordinal coordinates (work, duration, storage and change risk), each 0–3, with smaller preferable. Only two alternative acquisition routes are compared. These are priors, not measured costs. The recommendation follows from componentwise dominance given these assumptions. Detection, transfer to an Android-readable path and runtime validation remain separate steps. Search for alternatives is limited by this finite catalog.

The [clock ledger](timing.json) spans inventory through the last paired trial. UTC boundaries are coarse, individual trials use monotonic elapsed times. The initial setup proxy spans inventory completion for dependencies to plan.py creation, using timestamps retained in raw/plugin.txt. The two model markers inside the same shell command cover file materialization only. They cannot measure reasoning time. Diagnosis and optimization counters are nested within ranking, never added twice. Wall intervals include tool waiting and other research work. Earlier V10 development, prior conversations, preregistration, subsequent reporting and general software development are outside this case clock. Exact total human modeling and update labor is UNKNOWN. No independent troubleshooting arm was run. CPU vs GPU speed is a different estimand.

The native [activation check](raw/activation.txt) confirmed the stored opt-in copy and the absence of a globally registered GPU afterward. The [Qwen hypothesis](raw/hypothesis.txt) is a cleaned excerpt from a separate CPU-only query after the primary series (llama-cli, four threads, context 1024, 48-token cap, greedy). It mentions memory latency and bandwidth. No profiler confirmed causation. The check did not alter the graph. For an updated probe run collect.sh. For the post hoc test use a clean copy of this directory without nohost/, export MODEL and PLUGIN as above, then run python3 followup.py inside it.

## Secondary result
The two [follow-up runs](nohost) moved the model placement from Vulkan_Host to a CPU buffer for non-device weights. Vulkan host compute and output buffers remained. Rates were 1.24 and 1.45 tokens/s. Sampled peak swap was 1,956,164 and 1,738,800 KiB respectively, higher than in the first series. These later runs were neither randomized nor thermally matched. The lower-swap hypothesis is unsupported here. CPU remains faster.
