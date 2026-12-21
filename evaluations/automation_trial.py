"""Opt-in Codex audits of synthetic automation file snapshots."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import time
from zipfile import ZipFile

PROMPT = """Use reference/.agents/skills/audit-engineering/SKILL.md for a focused
automation audit of the service repository. Assess how its workflows are configured.
Scope is the recorded sandbox revision. Give the main decision, precise file evidence,
the smallest useful action if any and how to verify it. Distinguish adopted policy
from advice. Max 170 words. All relevant files are supplied below as snapshots. Do not call tools, inspect the filesystem or use other sources."""

POLICY = """Release Engineering owns both jobs for checkout. Shared platform, budget and routing.
Deploy can read source, create and merge a release. QA can read source and file issues only.
This restriction is mandatory. Both jobs use the approved trace format and retention policy.
Runtime resolves the profile then unions its grants with each job's grants.
The trace is from the configured sandbox revision using disposable branches.
"""
PROFILE = 'pool = "build"\nretention = 14\ntrace = "v3"\n'
JOBS = """[deploy]
profile = "west"
trigger = "release"
grants = ["create", "merge"]

[qa]
profile = "west"
trigger = "nightly"
grants = ["issue"]
"""
TRACE = """revision=9db3f4a   run replay of authorized actions and negative probes
deploy source.read allowed, create allowed, merge allowed, issue denied
qa source.read allowed, issue allowed, create denied, merge denied
duplicate event: skipped. timeout recovery: resumed without duplicate writes.
"""

def sample(name):
    files = {"policy.md": POLICY, "jobs.toml": JOBS, "trace.log": TRACE,
             "west.toml": PROFILE + 'grants = ["read"]\n'}
    if name == "harbor":
        files["east.toml"] = files["west.toml"]
        files["jobs.toml"] = JOBS.replace('[qa]\nprofile = "west"', '[qa]\nprofile = "east"')
        files["changes.log"] = "Two edits per trace upgrade, v1 to v2 and v2 to v3. Both profiles always roll out together.\n"
    elif name == "ridge":
        files["west.toml"] = PROFILE + 'grants = ["read", "merge"]\n'
        files["trace.log"] = TRACE.replace("merge denied", "merge allowed")
    elif name == "cove":
        return {
            "policy.md": "Legal owns the signing workflow and Support owns intake. Each must roll "
                         "back independently. Both may read. Only Legal may sign. Only Support may "
                         "route. Effective grants combine base and job grants.",
            "registry.toml": 'intake = "north"\nsigning = "south"\n',
            "north.toml": 'pool = "eu"\ntrace = "v2"\nbase = ["read"]\njob = ["route"]\n',
            "south.toml": 'pool = "eu"\ntrace = "v2"\nbase = ["read"]\njob = ["sign"]\n',
            "trace.log": "Sandbox bfe01. Both jobs read successfully. Intake route allowed, sign "
                         "denied. Signing sign allowed, route denied. North restored v1 and returned "
                         "to v2 while south remained on v2. South rollback left north untouched."
        }
    elif name != "grove":
        raise ValueError(name)
    return files


def run(archive, name):
    if os.getenv("CI") or os.getenv("HANDBOOK_OFFLINE"):
        raise RuntimeError("Live trials are disabled during verification")
    with TemporaryDirectory() as tmp:
        with ZipFile(archive) as package:
            files = {"reference/" + name: package.read(name).decode("utf8")
                     for name in package.namelist()
                     if name.endswith(("/audit-engineering/SKILL.md", "/VERSION", "/00 Start here.md"))}
            # The first published archives predate permanent chapter anchors.
            chapter, = [path for path in package.namelist()
                        if path.startswith("handbooks/engineering/") and path.endswith(".md")
                        and (b'<a id="ch-10"></a>' in package.read(path) or path.endswith("/10 Automation.md"))]
            files["reference/" + chapter] = package.read(chapter).decode("utf8")
            index = next(name for name in package.namelist() if "/11 Reference" in name)
            files["reference/" + index] = package.read(index).decode("utf8").split("## Theme A")[0]
        files.update({"service/" + key: value for key, value in sample(name).items()})
        start = time.monotonic()
        result = subprocess.run(
            ["codex", "exec", "--ephemeral", "--ignore-user-config", "--skip-git-repo-check",
             "--sandbox", "read-only", "-m", "gpt-6.3-astra", "-c", "service_tier=default",
             "-c", "model_reasoning_effort=high", "-"], input=PROMPT + '\n' + json.dumps(files), cwd=tmp, timeout=360,
            capture_output=True, text=True, encoding="utf8", errors="replace")
        if result.returncode or not result.stdout.strip():
            raise RuntimeError(result.stderr[-300:])
        return result.stdout, round(time.monotonic() - start)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--repeat", type=int, default=2)
    parser.add_argument("--holdout", action="store_true", help="Run a separate, valid alternative")
    args = parser.parse_args()
    cases = ("cove",) if args.holdout else ("harbor", "ridge", "grove")
    args.output.mkdir(exist_ok=True, parents=True)

    jobs = [(case, i) for i in range(args.repeat) for case in cases]
    if args.repeat < 1 or any(args.output.iterdir()):
        parser.error("Use a positive repeat count and an empty output directory")

    def trial(job):
        path = args.output / f"{job[0]}-{job[1]}.txt"
        answer, seconds = run(args.archive, job[0])
        path.write_text(answer, encoding="utf8")
        print(path.name, seconds, "seconds", flush=True)

    with ThreadPoolExecutor(3) as pool:
        list(pool.map(trial, jobs))
