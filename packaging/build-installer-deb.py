#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build a local, unsigned Debian package of the graphical installer."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parents[1]

def write(path,content,mode=0o644):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(content,encoding="utf-8")
    path.chmod(mode)

def build(output,version):
    if not re.fullmatch(r"[0-9][0-9A-Za-z.+~]*",version):
        raise ValueError("invalid Debian version")
    if output.exists() or output.is_symlink():
        raise FileExistsError("output already exists")
    if not output.parent.is_dir():
        raise ValueError("output parent does not exist")
    with tempfile.TemporaryDirectory(prefix="xnuva-installer-deb-") as tmp:
        root=Path(tmp)/"package"
        root.mkdir()
        write(root/"DEBIAN/control",
              "Package: xnuva-installer\n"
              f"Version: {version}\n"
              "Section: utils\nPriority: optional\nArchitecture: amd64\n"
              "Depends: python3 (>= 3.10), python3-tk\n"
              "Maintainer: XNUVA Blockchain Project\n"
              "Description: Experimental graphical cryptocurrency application installer\n"
              " Installs verified local release archives into per-user application storage.\n"
              " Does not modify wallet or blockchain data.\n")
        module=root/"usr/lib/xnuva-installer/installer"
        module.mkdir(parents=True)
        for name in ("__init__.py","__main__.py","core.py","gui.py"):
            shutil.copyfile(ROOT/"installer"/name,module/name)
            (module/name).chmod(0o644)
        write(root/"usr/bin/xnuva-installer",
              '#!/usr/bin/python3 -I\nimport sys\nsys.path.insert(0, "/usr/lib/xnuva-installer")\nfrom installer.gui import main\nmain()\n',0o755)
        write(root/"usr/share/applications/xnuva-installer.desktop",
              "[Desktop Entry]\nType=Application\nName=XNUVA Application Installer\n"
              "Exec=/usr/bin/xnuva-installer\nIcon=system-software-install\n"
              "Terminal=false\nCategories=Utility;\n")
        shutil.copyfile(ROOT/"LICENSE",root/"usr/lib/xnuva-installer/LICENSE")
        # No maintainer scripts, services or privileged wallet actions.
        package=Path(tmp)/"xnuva-installer.deb"
        subprocess.run(["dpkg-deb","--root-owner-group","--build",str(root),str(package)],check=True)
        with package.open("rb") as src,output.open("xb") as dst:
            shutil.copyfileobj(src,dst)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--version",default="0.1.0~experimental1")
    a=p.parse_args()
    build(a.output,a.version)
