"""Serial trials. First stdout byte is a proxy including startup and buffering."""
import os, sys, json, subprocess, selectors, time, re
from pathlib import Path
from datetime import datetime, timezone

def trial(name, out, extra=()):
    layers = 0 if name.startswith("cpu") else int(name.split("-")[0][3:])
    cmd = ["llama-completion", "-m", os.environ["MODEL"], "-p", "List the integers from 1 to 20.",
           "-t","4","-c","4096","-n","32","--seed","42","--temp","0","-ngl",str(layers),
           "--no-display-prompt","--no-conversation","--no-warmup","--fit","off","--perf","--no-repack","-b","64","-ub","64","-lv","4"]
    cmd.extend(extra)
    env = os.environ.copy()
    if layers:
        env["GGML_BACKEND_PATH"] = env["PLUGIN"]
    else:
        env.pop("GGML_BACKEND_PATH", None)
    start = datetime.now(timezone.utc).isoformat()
    t = time.monotonic()
    first, data, samples = None, b"", []
    with (out/(name+".log")).open("xb") as f:
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=f, env=env, stdin=subprocess.DEVNULL)
        with selectors.DefaultSelector() as sel:
            sel.register(proc.stdout, selectors.EVENT_READ)
            while proc.poll() is None:
                elapsed = time.monotonic()-t
                if elapsed > 240:
                    proc.kill()
                    proc.wait()
                    break
                try:
                    status = Path(f"/proc/{proc.pid}/status").read_text()+Path("/proc/meminfo").read_text()
                    metrics = dict(re.findall(r"^(VmRSS|VmSwap|MemAvailable|SwapFree):\s+(\d+)",status,re.M))
                    samples.append([round(elapsed,3),{k:int(v) for k,v in metrics.items()}])
                except OSError:
                    pass
                if sel.select(.5):
                    chunk = os.read(proc.stdout.fileno(),4096)
                    if chunk and first is None:
                        first = time.monotonic()-t
                    data += chunk
            data += proc.stdout.read()
    result = dict(start=start, cmd=cmd, returncode=proc.returncode, elapsed=time.monotonic()-t,
                  first_stdout_s=first, text=data.decode(errors="replace"), samples_kib=samples)
    (out/(name+".json")).write_text(json.dumps(result, indent=1))
    print(name, proc.returncode, result["elapsed"], first, repr(result["text"][:80]), flush=True)
    if proc.returncode:
        sys.exit(1)

if __name__ == "__main__":
    for name in sys.argv[1:]:
        trial(name,Path(os.environ.get("OUT","raw")))
