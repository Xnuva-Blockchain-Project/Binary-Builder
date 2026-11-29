# SPDX-License-Identifier: MIT
import io
from pathlib import Path
import tarfile
import tempfile
import unittest
from installer.core import unpack, PROFILES, digest, desktop_text

class InstallerTests(unittest.TestCase):
    def archive(self,path,extra=None):
        with tarfile.open(path,"w:gz") as tar:
            for name in PROFILES["aurzola"][1:]:
                data=b"\x7fELF\x02\x01"+bytes(12)+b"\x3e\x00"+b"fixture"
                member=tarfile.TarInfo("release/bin/"+name)
                member.size=len(data)
                tar.addfile(member,io.BytesIO(data))
            if extra:
                tar.addfile(extra)
    def test_unpack_and_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            a=root/"release.tar.gz"
            self.archive(a)
            out=root/"out"; out.mkdir()
            unpack(a,out,"aurzola")
            self.assertEqual(set(p.name for p in (out/"bin").iterdir()),set(PROFILES["aurzola"][1:]))
            self.assertEqual(len(digest(a)),64)
            self.assertIn('Exec="'+str(root/'current/bin/aurzola-qt')+'"',desktop_text(root,"aurzola"))
    def test_reject_traversal_and_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for i,name in enumerate(("../outside","release/bin/link")):
                m=tarfile.TarInfo(name)
                m.type=tarfile.SYMTYPE
                m.linkname="/etc/passwd"
                a=root/f"{i}.tar.gz"; self.archive(a,m)
                out=root/f"out{i}"; out.mkdir()
                with self.assertRaises(ValueError):
                    unpack(a,out,"aurzola")
            self.assertFalse((root/"outside").exists())

if __name__=="__main__":
    unittest.main()
