# INS-001 — Universal installer

Experimental Linux x86_64 per-user installation module; first profile Aurzola.
No live installation, release publication, root access or wallet conversion.
No network download: use a qualified release archive and independently trusted
SHA-256. A checksum alone is not a publisher signature. Signature verification
and package provenance must be qualified before production distribution.

    python3 -m unittest discover -s tests -v
    python3 -m installer.gui

GUI requires Python 3 and Tk. The GUI performs verification and install/upgrade
in a worker thread. Native double-click package delivery remains pending.
CLI example:

    python3 -m installer --coin aurzola --confirm-closed install --archive RELEASE.tar.gz --sha256 TRUSTED_HASH --version VERSION

Expected archive layout: bin/ or one release directory containing bin/ and
six Aurzola tools: aurzolad, aurzola-cli, aurzola-wallet, aurzola-tx,
aurzola-util, aurzola-qt. Other regular archive entries are ignored, not
installed. Links, special files, traversal, duplicate required binaries,
oversize payloads and incorrect ELF architecture are rejected. Actual
release archive layout, dependencies, binary signatures, executable metadata
and GUI launch still require qualification. Generic desktop icon initially.

Applications are installed in XDG_DATA_HOME/xnuva-apps/aurzola/versions,
with a stable current symlink and desktop entry under applications.
Each new release is staged before activation. Previous binaries remain.
Never run as root. Use a private local user-owned data directory; this
is not a defense against another malicious process running as the same user.
Close all wallet/daemon processes and independently back up wallet data first:
the confirmation is an operator assertion, not a process detector.

Explicit select switches to an existing binary version; this is NOT wallet
database rollback. Do not downgrade unless wallet and chainstate compatibility
is separately established. Deactivate removes only the managed launcher and
current pointer, retains installed binaries and all data. No application
is automatically launched and no mining is enabled. No automatic migration.
Do not point XDG_DATA_HOME at wallet storage or a shared directory.

Further work: end-to-end install/upgrade/deactivate and failure tests, managed
version integrity on rollback, project icons, reproducible .deb and other
native packages, Windows/macOS profiles, signatures, dependency checks and
additional currency profiles. Each release requires Golden Standard
qualification; this branch is not production approved.
