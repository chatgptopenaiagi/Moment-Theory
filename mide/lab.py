"""Simulated inputs only. No shell, telemetry or external transition imports."""
from fractions import Fraction as Q

GOAL = "RENDER_IMAGE_WITH_BLENDER"
TYPES = dict(hardware="PHYSICAL_CONSTRAINT", shared="STRUCTURAL_CONSTRAINT",
             input="INFORMATION_DEFICIT", recipe="KNOWLEDGE_DEFICIT",
             ram="MEMORY_LIMIT", compute="COMPUTATIONAL_LIMIT",
             cpu="EXECUTION_LIMIT", gpu="EXECUTION_LIMIT", runtime="RESOURCE_DEFICIT",
             checkpoint="RESOURCE_DEFICIT", lost="IRREVERSIBLE_TRANSITION",
             arch_lib="RESOURCE_DEFICIT", deb_lib="RESOURCE_DEFICIT",
             arch_blender="RESOURCE_DEFICIT", deb_blender="RESOURCE_DEFICIT")
UNITS = ["credits", "joules", "setup_seconds", "bits", "operations", "parts"]


def graph():
    edges = []
    def add(u, v, *needs):
        edges.append([u, v, list(needs)])
    add("Termux", "mount", "shared")
    add("mount", "scene", "input")
    add("scene", "plan", "recipe")
    for os in ("arch", "deb"):
        add("plan", os)
        add(os, os+"_bin", os+"_blender")
        add(os+"_bin", os+"_ready", os+"_lib", "runtime")
        add(os+"_ready", "loaded", "ram")
    add("loaded", "compatible", "hardware")
    add("compatible", "CPU", "cpu")
    add("compatible", "GPU", "gpu")
    for device in ("CPU", "GPU"):
        add(device, "render", "compute", "runtime")
    add("render", "interrupted")
    add("interrupted", "resume", "checkpoint")
    add("resume", "render", "runtime")
    add("render", "pixels", "slot")
    add("pixels", GOAL, "shared")
    add("scene", "erased")
    return edges


def scenario(i, scale="1"):
    names = ["ready", "ram", "joint", "disjoint", "instant", "choice", "reuse",
             "erased", "cannot_execute", "cannot_plan", "budget", "forgery",
             "immutable", "sequence", "scales", "resume", "zero_reference",
             "partial", "missing_data", "inconsistent", "no_resource", "late", "combined"]
    w = {k: ["0", str(12*Q(scale))] for k in "PCRA"}
    w.update(L=["0", str(10*Q(scale))], duration=str(2*Q(scale)), latency=scale)
    m = dict(id=f"{i:02}-{names[i-1]}" + ("-"+scale.replace("/", "_") if i == 15 else ""),
             version="MIDE-10.0.1", source="SIMULATED", start="Termux", goal=GOAL,
             edges=graph(), missing=[], actions={}, units=UNITS, types=TYPES, windows=w,
             budget=10000, data="complete")
    def action(name, grants, price, energy=1, setup=1, bits=0, ops=1, parts=0, requires=()):
        m["actions"][name] = dict(grants=grants.split(), requires=list(requires),
                                  cost=[price, energy, setup, bits, ops, parts])
    def lack(keys):
        m["missing"] = keys.split()
    if i in (2, 3, 6, 18):
        lack("ram")
        action("expand", "ram", 8, 1, parts=1)
    if i == 3:
        lack("ram shared input")
        action("mount", "shared", 1)
        action("copy", "input", 2, bits=100)
    if i == 4:
        w.update(C=["0", "5"], R=["6", "12"])
        action("reschedule", "slot", 2)
    if i == 5:
        w.update(C=["0", "7"], R=["5", "12"])
    if i in (6, 18):
        action("tile", "ram", 2, 7, 4, ops=12)
        action("replace", "ram", 12, 5, 3, parts=2)
    if i == 7:
        lack("runtime")
        action("install", "runtime", 3)
    if i == 8:
        m.update(start="erased", prior_move=["scene", "erased"])
        action("buy_ram", "ram", 4)
    if i == 9:
        lack("cpu gpu")
        action("driver", "gpu", 3)
        action("enable_cpu", "cpu", 1)
    if i == 10:
        lack("recipe")
        action("learn", "recipe", 1, bits=20)
    if i == 11:
        m["budget"] = 1
    if i == 13:
        lack("hardware")
        action("reinstall", "runtime", 3)
    if i == 14:
        lack("arch_lib deb_lib shared")
        action("mount", "shared", 1)
        action("install_arch", "arch_lib", 2, requires=["mount"])
        action("install_deb", "deb_lib", 4, requires=["mount"])
    if i == 16:
        m["start"] = "interrupted"
        lack("checkpoint")
        action("restore_backup", "checkpoint", 3)
    if i == 17:
        w.update(L=["2", "2"], latency="0")
    if i == 18:
        lack("ram gpu")
        m["actions"]["tile"]["grants"].append("gpu")
        m["budget"] = 32
    if i == 19:
        m["data"] = "incomplete"
    if i == 20:
        w["P"] = ["9", "1"]
    if i in (21, 23):
        w["R"] = []
        action("supply", "slot", 3, parts=1)
    if i == 22:
        w["latency"] = "11"
        action("precompute", "slot", 4, ops=100)
    if i == 23:
        lack("ram")
        action("expand", "ram", 8, parts=1)
    return m


def suite():
    for i in range(1, 24):
        for scale in (["1/1000", "1", "31557600000000"] if i == 15 else ["1"]):
            yield scenario(i, scale)
