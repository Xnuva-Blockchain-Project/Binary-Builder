# Platform and distribution roadmap

The objective is to meet or exceed the original Wallet-Builder's breadth where technically viable. This is a roadmap, not a support claim. No target is release-qualified. Only native Linux x86-64 orchestration is implemented experimentally; even that has not yet completed an actual build through the module.

## Target matrix

| Target | Status | Scope |
| --- | --- | --- |
| linux-x86_64 | experimental-implemented | native Linux build; execution not verified |
| linux-aarch64 | planned-high | native or cross build |
| linux-i686 | investigate | RandomX, Qt and toolchain compatibility |
| linux-armhf | investigate | RandomX, Qt and toolchain compatibility |
| linux-riscv64 | future | architecture feasibility |
| windows-x86_64 | planned-high | MinGW cross build and native runtime validation |
| windows-i686 | investigate | OS, RandomX and Qt compatibility |
| windows-arm64 | future | toolchain feasibility |
| macos-x86_64 | planned-high | SDK and signing feasibility |
| macos-arm64 | planned-high | SDK and signing feasibility |
| freebsd-x86_64 | future | native dependency feasibility |
| freebsd-arm64 | future | native dependency feasibility |

The seven historical Wallet-Builder target families are represented, including legacy 32-bit targets as investigations. Apple Silicon, Windows ARM64, RISC-V and FreeBSD extend the research scope. Unsupported combinations must fail closed. The roadmap does not alter the CLI's currently implemented target list.

## Linux distribution compatibility

- Ubuntu
- Debian
- Linux Mint
- Fedora
- Rocky Linux
- AlmaLinux
- Arch Linux
- openSUSE
- Raspberry Pi OS — ARM hardware qualification
- Manjaro
- Alpine Linux — separate musl investigation

Prefer portable per-architecture binaries built against a deliberately selected compatibility baseline. Record exact distribution versions, architecture, glibc or musl, kernel, Qt/runtime dependencies and package installation results; do not claim compatibility solely because compilation succeeds. Test GUI and daemon separately. Verify native CPU features and RandomX correctness on real target hardware, including ARM; emulation is supplementary evidence only.

## Packaging candidates

| Family | Format |
| --- | --- |
| Linux | tar.gz |
| Debian-family | deb |
| RPM-family | rpm |
| Linux GUI | AppImage |
| Windows | zip / exe installer |
| macOS | dmg |

These are planned formats, not available downloads. Verify installation, upgrades, clean removal, dynamic dependencies, artifact hashes and reproducibility. For signed artifacts distinguish unsigned reproducibility from signing/notarisation. Respect SDK licences and platform requirements.

## Qualification order

1. Denzuve Linux x86-64: module tests, isolated build, native runtime and Golden Standard gates.
2. Windows x86-64 and Linux ARM64; separate adapters and native verification.
3. macOS Intel and Apple Silicon, subject to verified SDK/toolchain access.
4. Investigate legacy 32-bit and future architectures; document blockers or unsupported targets.
5. Adopt only individually qualified targets for Aurzola, Sestovi, Asveru and Duprezo.

No automatic publication, production wallet access or mainnet activation. No architecture or distribution is promised until qualified. The machine-readable inventory is [platforms/matrix.json](../platforms/matrix.json); it is descriptive, not executable configuration.
