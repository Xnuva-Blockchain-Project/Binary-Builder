"""Experimental native build orchestration. Never publishes releases."""
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_profile(name):
    if name != "denzuve":
        raise ValueError("Only the Denzuve reference profile is implemented")
    p = json.loads((ROOT / "profiles" / (name + ".json")).read_text())
    if not re.fullmatch(r"[0-9a-f]{40}", p["commit"]):
        raise ValueError("Exact commit required")
    if p["repository"] != "https://github.com/Xnuva-Blockchain-Project/Denzuve.git":
        raise ValueError("Unexpected source repository")
    if p["source_directory"] != "taox-core" or p["platform"] != "linux-x86_64":
        raise ValueError("Unsupported source or platform")
    for name in p["artifacts"]:
        if not re.fullmatch(r"[a-z0-9-]+", name):
            raise ValueError("Invalid artifact name")
    if not p["artifacts"] or len(set(p["artifacts"])) != len(p["artifacts"]):
        raise ValueError("Missing or duplicate artifacts")
    for flag in ("-DBUILD_TESTS=ON", "-DBUILD_GUI_TESTS=ON", "-DTAO_ENABLE_RANDOMX=ON"):
        if flag not in p["cmake_options"]:
            raise ValueError("Required build option missing: " + flag)
    return p

def commands(p, workspace, jobs):
    source = workspace / "source"
    build = workspace / "build"
    return [
        ["git", "clone", "--no-checkout", p["repository"], str(source)],
        ["git", "-C", str(source), "checkout", "--detach", p["commit"]],
        ["git", "-C", str(source), "submodule", "update", "--init", "--recursive"],
        ["cmake", "-S", str(source / p["source_directory"]), "-B", str(build),
         "-DCMAKE_BUILD_TYPE=Release", *p["cmake_options"]],
        ["cmake", "--build", str(build), "--parallel", str(jobs)],
        ["ctest", "--test-dir", str(build), "-N"],
        ["ctest", "--test-dir", str(build), "--output-on-failure", "--no-tests=error", "--parallel", str(jobs)],
    ]

def run(p, workspace, jobs):
    if platform.system() != "Linux" or platform.machine() not in ("x86_64", "AMD64"):
        raise ValueError("Native Linux x86-64 required")
    if jobs < 1:
        raise ValueError("Jobs must be positive")
    for tool in ("git", "cmake", "ctest"):
        if not shutil.which(tool):
            raise RuntimeError("Missing tool: " + tool)
    workspace = workspace.resolve()
    workspace.mkdir(parents=True, exist_ok=False)
    manifest = {"profile": p, "status": "FAILED_OR_INCOMPLETE", "release_approved": False,
                "host": platform.platform(), "artifacts": {}, "completed_stages": []}
    def save():
        (workspace / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    save()
    with (workspace / "build.log").open("w") as log:
        for tool in ("git", "cmake", "ctest"):
            subprocess.run([tool, "--version"], stdout=log, stderr=subprocess.STDOUT, check=True)
        for i, cmd in enumerate(commands(p, workspace, jobs)):
            log.write(json.dumps(cmd) + "\n")
            log.flush()
            subprocess.run(cmd, cwd=workspace, stdout=log, stderr=subprocess.STDOUT, check=True)
            if i == 1:
                actual = subprocess.check_output(["git", "-C", str(workspace / "source"), "rev-parse", "HEAD"], text=True).strip()
                if actual != p["commit"]:
                    raise RuntimeError("Source commit mismatch")
            manifest["completed_stages"].append(i)
            save()
    for name in p["artifacts"]:
        path = workspace / "build" / "bin" / name
        if not path.is_file() or path.is_symlink() or not os.access(path, os.X_OK):
            raise RuntimeError("Missing executable: " + name)
        with path.open("rb") as stream:
            if stream.read(4) != b"\x7fELF":
                raise RuntimeError("Not an ELF executable: " + name)
            stream.seek(0)
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        manifest["artifacts"][name] = digest.hexdigest()
    manifest["status"] = "EXPERIMENTAL_BUILD_AND_CTEST_PASS"
    save()
