# Binary Builder

Shared cross-platform build, qualification and packaging infrastructure for the XNUVA Blockchain Project.

**Status: experimental native Linux build foundation — not qualified.**

Denzuve Transition Release 1 is the intended reference implementation. Subsequent adoption by the Aurzola (AUZV), Sestovi (SEZQ), Asveru (ASVR) Duprezo (DPZE) and Numoneta (NUMT, separate revival) projects requires independent qualification. No consensus, wallet, monetary policy or network activation changes are in scope.

## Experimental usage

Requires Python 3, Git, CMake 3.22+, C++20 toolchain and Denzuve's native build dependencies (including Qt 6). The default command only prints a plan:

```sh
python3 build.py denzuve --workspace /tmp/denzuve-builder-lab --jobs 2
python3 -m unittest discover -s tests -v
```

Add `--execute` only on a dedicated development machine with a new workspace. It clones the pinned source, builds and runs CTest; failures stop execution and leave evidence. No production wallets, release publication or node runtime commands are involved. Host dependencies are not yet pinned; full Denzuve compilation has not been verified through this module.

See [technical references](documentation/references.md).

## Platform roadmap

The [platform and distribution roadmap](documentation/platform-roadmap.md) records the original Wallet-Builder target families and additional modern candidates. Linux x86-64 is the only implemented experimental target; no platform or distribution is qualified. The [machine-readable matrix](platforms/matrix.json) is a planning inventory, not an executable target list.

## Modules

- core: orchestration and fail-closed build lifecycle
- profiles: coin-specific configuration and pinned source identity
- platforms: target-specific adapters
- toolchains and dependencies: pinned compilers, SDKs and dependency inputs
- packaging: deterministic archives and installers
- verification: tests, checksums and independent reproducibility evidence
- security: provenance and signing policy
- manifests: machine-readable release evidence
- tests: builder qualification
- documentation: architecture and release gates

See [architecture](documentation/architecture.md) and [qualification](documentation/qualification.md).

## Governance

Reliability first, release second. The Golden Standard Handbook governs release approval. Compilation success is not release approval. No automatic publication or mainnet activation.

The public [Wallet-Builder](https://github.com/flyinghuman/Wallet-Builder) repository inspired the general automation concept; no external script code is incorporated. Use each project's qualified CMake and depends infrastructure, respecting upstream licences and attribution.

MIT covers original builder code only; third-party components retain their own licences.

**29 November 2026 — sixth currency proposal:** [Numoneta (NUMT)](https://github.com/Xnuva-Blockchain-Project/Numoneta) is the separate proposed revival of the historical AMLToken/ABTC precursor blockchain. Historical SHA256d, genesis, ledger, keys and ownership are preserved; modernisation, prospective RandomX and monetary changes require independent qualification and explicit approval. No production release or activation is implied; the existing five-currency priorities remain unchanged.

## Universal installation module (experimental)

The Linux per-user [installer foundation](documentation/universal-installer.md) and [Debian package builder](documentation/installer-qualification.md) are under development. Aurzola is the first profile. Application binaries are separate from wallet and chain data; no automatic launch, migration or mining.
