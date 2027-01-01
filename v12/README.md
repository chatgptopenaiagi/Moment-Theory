# Evidence-based accessibility and AI diagnostic intelligence

Experimental V12.0 · Founder and Concept Originator — Mihai-Bogdan Simion

[Locked design](PROTOCOL.md) · [Order replication](REPEAT.md) · [Results](RESULTS.md) · [Română](../docs/ro.md) · [Deutsch](../docs/de.md)

## Scope and reproduction

The evidence projection uses the fixed-graph V10 search. V11 exact snapshot records remain independently replayable. V12 stores the trusted register separately and replays claims against its current bytes and artifact hashes. A scope names a specific environment and trial. The [Vulkan trace](trace.json) documents one previously completed trial, not a prediction. Recreating trace.json changes what is trusted, so check the stored files first. The checker independently rebuilds both projections and uses the V10 checker kernel without importing search, the model or AI tooling. It accepts an abstention only as a nonclaim. It cannot authenticate a claimed experiment or validate a physical premise.

Use Python 3.11+ from the root.

```sh
python3 -IS v12/check.py v12/trace.json v12/certificate.json
python3 -m unittest v12.test_evidence
python3 -m v12.compare
git diff --exit-code -- v12/*-summary.json
```

For new runs, use [Qwen2.5-0.5B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/9217f5db79a29953eb74d5343926648285ec7e67), qwen2.5-0.5b-instruct-q4_k_m.gguf. Weights are not distributed here. Start `sh v12/launch.sh /absolute/path/to/weights.gguf` with Termux llama.cpp 1.3.0 and wait for readiness. From a second shell set S to the printed directory and run:

```sh
python3 -m v12.bench "$S/m.sock" /tmp/new-order-1.jsonl 12001
python3 -m v12.bench "$S/m.sock" /tmp/new-order-2.jsonl 12002
```

Stop the foreground process after use. The temporary directory holds the disposable model copy. Reports use exclusive creation. Only model prompts reach the inference interface. The one-token grammar makes the action space auditable but strongly restricts reasoning. The model does not have an interactive shell or a multi-step dialogue. Results describe synthetic gate diagnostics. The case names are analogies for real faults. No actual APK, GPU or system modification is benchmarked.

Read each JSONL row as one isolated decision. Indices start at zero. The four phases are measured in ns in protocol order. Letter B as an answer means “repair first” in every support arm. A fixed local command did not use a paid inference API. Monetary cost and energy are unknown. The benchmark estimates recurring machine costs. It does not measure writing the rules, benchmark construction, server loading or prior model engineering. Background audit activity on the handset may influence timing. Different advice lengths incur different token counts; the output budget is identical. Context reset is checked by requiring cache_n zero. Model parameters remain unchanged.

Qwen3-4B was separately asked for a dependency-diagnosis error. It suggested failing to check undocumented dependency versions. This is an unvalidated hypothesis, not an evaluation label. Its short calibration reached 3.21 prompt tokens/s. The smaller evaluation model allowed paired replication in the available device session. The two order seeds vary execution order only. They do not establish generalization to other models or sampling seeds.
