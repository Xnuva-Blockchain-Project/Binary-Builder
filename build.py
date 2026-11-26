#!/usr/bin/env python3
import argparse
import json
import os
from pathlib import Path
from core.runner import load_profile, commands, run

def main():
    parser = argparse.ArgumentParser(description="Experimental Binary-Builder")
    parser.add_argument("coin", choices=["denzuve"])
    parser.add_argument("--platform", choices=["linux-x86_64"], default="linux-x86_64")
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1))
    parser.add_argument("--execute", action="store_true", help="Actually clone, build and test; default is plan only")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("jobs must be positive")
    p = load_profile(args.coin)
    if args.execute:
        run(p, args.workspace, args.jobs)
    else:
        print(json.dumps({"release_approved": False, "commands": commands(p, args.workspace.resolve(), args.jobs)}, indent=2))

if __name__ == "__main__":
    main()
