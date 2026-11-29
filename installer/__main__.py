# SPDX-License-Identifier: MIT
import argparse
import json
from pathlib import Path
from .core import install, select, deactivate

def main():
    p=argparse.ArgumentParser(description="XNUVA verified per-user installer (Linux experimental)")
    p.add_argument("--coin",choices=["aurzola"],default="aurzola")
    p.add_argument("--confirm-closed",action="store_true",required=True)
    s=p.add_subparsers(dest="action",required=True)
    i=s.add_parser("install")
    i.add_argument("--archive",type=Path,required=True)
    i.add_argument("--sha256",required=True)
    i.add_argument("--version",required=True)
    r=s.add_parser("select")
    r.add_argument("--version",required=True)
    s.add_parser("deactivate")
    a=p.parse_args()
    if a.action=="install":
        print(json.dumps(install(a.coin,a.archive,a.sha256,a.version,closed=a.confirm_closed)))
    elif a.action=="select":
        select(a.coin,a.version,closed=a.confirm_closed)
    else:
        deactivate(a.coin,closed=a.confirm_closed)

if __name__=="__main__":
    main()
