# SPDX-License-Identifier: MIT
"""Verified archive installation without touching cryptocurrency data."""
import contextlib
import fcntl
import hashlib
import os
from pathlib import Path, PurePosixPath
import platform
import re
import shutil
import stat
import tarfile
import tempfile

# Profiles identify application binaries, never wallet/database paths.
PROFILES = {"aurzola": ("Aurzola", "aurzolad", "aurzola-cli", "aurzola-wallet",
                        "aurzola-tx", "aurzola-util", "aurzola-qt")}
MAX_ARCHIVE = 512 * 1024 * 1024
MAX_EXPANDED = 1024 * 1024 * 1024
MARKER = "# Managed by XNUVA universal installer\n"

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

def checked_dir(path):
    if path.is_symlink():
        raise ValueError("symlink in managed directory")
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    if not path.is_dir() or path.stat().st_uid != os.getuid():
        raise ValueError("managed directory must be user owned")
    return path

def data_home():
    p = Path(os.environ.get("XDG_DATA_HOME") or Path.home()/".local/share")
    if not p.is_absolute():
        raise ValueError("XDG_DATA_HOME must be absolute")
    return p

@contextlib.contextmanager
def locked(coin, data):
    if os.getuid() == 0:
        raise ValueError("run as desktop user, never root")
    if coin not in PROFILES:
        raise ValueError("currency adapter not implemented")
    root = checked_dir(checked_dir(data/"xnuva-apps")/coin)
    lock = os.open(root/".install.lock",os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
    try:
        if not stat.S_ISREG(os.fstat(lock).st_mode):
            raise ValueError("invalid lock")
        fcntl.flock(lock,fcntl.LOCK_EX)
        yield root
    finally:
        os.close(lock)

def atomic_text(path, text, mode=0o644):
    fd, tmp = tempfile.mkstemp(dir=path.parent,prefix=".xnuva-")
    try:
        with os.fdopen(fd,"w") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp,mode)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def sync_dir(path):
    fd=os.open(path,os.O_RDONLY|os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)

def desktop_path(data,coin):
    return checked_dir(data/"applications")/("xnuva-"+coin+".desktop")

def desktop_text(root,coin):
    label,*bins=PROFILES[coin]
    exe=str(root/"current"/"bin"/bins[-1])
    # Desktop Entry Exec is not shell syntax. Restrict unusual metacharacters
    # rather than attempting a general escaping implementation.
    if not re.fullmatch(r"[A-Za-z0-9_./ +@-]+",exe):
        raise ValueError("unsupported characters in launcher path")
    return (MARKER+"[Desktop Entry]\nType=Application\nName="+label+" Core\n"
            +'Exec="'+exe+'"\nIcon=applications-finance\nTerminal=false\n'
            +"Categories=Finance;Network;\nStartupNotify=true\n")

def check_launcher(path,expected):
    if path.is_symlink() or (path.exists() and
        (not path.is_file() or path.read_text()!=expected)):
        raise ValueError("existing launcher not managed by this installer")

def current_target(root):
    current=root/"current"
    if not current.is_symlink():
        if current.exists():
            raise ValueError("unmanaged current path")
        return None
    value=os.readlink(current)
    if not re.fullmatch(r"versions/[A-Za-z0-9][A-Za-z0-9._-]{0,95}",value):
        raise ValueError("invalid managed current link")
    return value

def switch(root,target):
    temp=root/".next-current"
    if temp.exists() or temp.is_symlink():
        if not temp.is_symlink():
            raise ValueError("unexpected pending link")
        temp.unlink()
    temp.symlink_to(target)
    os.replace(temp,root/"current")
    sync_dir(root)

def unpack(archive, dest, coin):
    wanted=set(PROFILES[coin][1:])
    seen=set()
    total=0
    count=0
    bindir=dest/"bin"
    bindir.mkdir(mode=0o700)
    with tarfile.open(archive,"r:gz") as tar:
        for m in tar:
            count+=1
            total+=m.size
            p=PurePosixPath(m.name)
            if (count>2048 or total>MAX_EXPANDED or m.size<0 or p.is_absolute()
                or ".." in p.parts or not p.parts or "\\" in m.name):
                raise ValueError("unsafe archive path or size")
            if m.isdir():
                continue
            if not m.isfile() or m.issparse():
                raise ValueError("archive links and special files are forbidden")
            # Accept bin/name or one release-directory prefix/bin/name.
            if len(p.parts) not in (2,3) or p.parts[-2]!="bin" or p.name not in wanted:
                continue
            if p.name in seen:
                raise ValueError("duplicate executable")
            seen.add(p.name)
            target=bindir/p.name
            with tar.extractfile(m) as src, target.open("xb") as out:
                shutil.copyfileobj(src,out)
                out.flush()
                os.fsync(out.fileno())
            # Check Linux x86_64 ELF header before making executable.
            with target.open("rb") as f:
                hdr=f.read(20)
            if len(hdr)!=20 or hdr[:6]!=b"\x7fELF\x02\x01" or hdr[18:20]!=b"\x3e\x00":
                raise ValueError("expected Linux x86_64 executable")
            target.chmod(0o700)
    if seen!=wanted:
        raise ValueError("archive missing expected application binaries")
    sync_dir(bindir)

def install(coin,archive,sha256,version,*,closed=False,data=None):
    if not closed:
        raise ValueError("close wallet and daemon before installing or upgrading")
    if platform.system()!="Linux" or platform.machine() not in ("x86_64","AMD64"):
        raise ValueError("only Linux x86_64 is implemented")
    if not re.fullmatch(r"[0-9a-fA-F]{64}",sha256) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}",version):
        raise ValueError("invalid trusted checksum or version")
    data=data or data_home()
    with locked(coin,data) as root:
        old=current_target(root)
        versions=checked_dir(root/"versions")
        label=version+"-"+sha256.lower()[:16]
        final=versions/label
        if final.exists() or final.is_symlink():
            raise ValueError("version already staged; use explicit selection")
        launcher=desktop_path(data,coin)
        text=desktop_text(root,coin)
        check_launcher(launcher,text)
        with tempfile.TemporaryDirectory(prefix=".install-",dir=root) as tmp:
            work=Path(tmp)
            local=work/"archive.tar.gz"
            # Hash a private copy so validation and extraction consume identical bytes.
            with archive.open("rb") as src, local.open("xb") as out:
                remaining=MAX_ARCHIVE
                while True:
                    chunk=src.read(1024*1024)
                    if not chunk: break
                    remaining-=len(chunk)
                    if remaining<0: raise ValueError("archive too large")
                    out.write(chunk)
            if digest(local)!=sha256.lower():
                raise ValueError("release checksum mismatch")
            release=work/"release"
            release.mkdir(mode=0o700)
            unpack(local,release,coin)
            atomic_text(release/"release.sha256",sha256.lower()+"\n",0o600)
            sync_dir(release)
            os.rename(release,final)
            sync_dir(versions)
        # The old version remains intact; activation is a single atomic symlink switch.
        # Install launcher first: if activation fails, it still refers to the old version.
        atomic_text(launcher,text)
        switch(root,"versions/"+label)
        return {"active":label,"previous":old,"wallet_data_changed":False}

def select(coin,version,*,closed=False,data=None):
    if not closed:
        raise ValueError("close wallet and daemon; verify database compatibility first")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,95}",version):
        raise ValueError("invalid staged version")
    data=data or data_home()
    with locked(coin,data) as root:
        current_target(root)
        target=root/"versions"/version
        if target.is_symlink() or not target.is_dir() or not (target/"release.sha256").is_file():
            raise ValueError("not a managed installed version")
        if any(not (target/"bin"/b).is_file() or (target/"bin"/b).is_symlink() for b in PROFILES[coin][1:]):
            raise ValueError("installed version incomplete")
        launcher=desktop_path(data,coin)
        text=desktop_text(root,coin)
        check_launcher(launcher,text)
        atomic_text(launcher,text)
        switch(root,"versions/"+version)

def deactivate(coin,*,closed=False,data=None):
    if not closed:
        raise ValueError("close wallet and daemon before removing launcher")
    data=data or data_home()
    with locked(coin,data) as root:
        old=current_target(root)
        launcher=desktop_path(data,coin)
        check_launcher(launcher,desktop_text(root,coin))
        if launcher.exists():
            launcher.unlink()
        if old:
            (root/"current").unlink()
        sync_dir(root)
        # Deliberately retain version directories and all wallet/chain/config files.
