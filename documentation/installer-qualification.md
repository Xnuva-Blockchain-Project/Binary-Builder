# INS-002 — Debian/Ubuntu installer packaging and qualification

Build locally, without root:

    python3 packaging/build-installer-deb.py --output /tmp/xnuva-installer.deb

The generated unsigned amd64 package contains the Python module, launcher,
desktop menu entry and declared Python/Tk dependencies. It contains no
wallet, cryptocurrency binaries, maintainer scripts or system services.
Install the package using a supported desktop package manager in a test VM,
then launch XNUVA Application Installer as a normal desktop user. The
installer refuses to perform application installation as root. Release
archive and separately trusted SHA-256 are still required. This is a
two-step workflow until a signed bundled end-user package is qualified.

## Required tests

- Clean supported Ubuntu and Debian desktop installation, dependencies,
  menu entry, application launch and package removal.
- Verify actual Aurzola release archive layout and dependency compatibility.
- Install an authenticated release in a new user account; verify six binary
  versions, application launcher, icon, and first-run behaviour.
- Reject incorrect checksums, malformed archives, traversal, links, wrong
  architecture, missing tools and conflicting unmanaged launchers.
- Upgrade with wallet and daemon closed; confirm existing wallet, config
  and chain data remain unchanged; ensure failed archive verification
  leaves prior active binary untouched.
- Test interruptions around staging, launcher update and atomic activation.
- Check explicit prior binary selection only with separately qualified
  database compatibility; never treat binary rollback as wallet rollback.
- Deactivate and remove installer package; preserve all wallet data.
- Add signed release provenance, reproducibility evidence, currency icons
  and profiles only after qualification. No production publication.

The package builder is source only. No .deb has been built or installed by
this commit, and no production release has been approved.
