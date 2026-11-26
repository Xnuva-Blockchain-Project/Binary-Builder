# Binary Builder

Shared cross-platform build, qualification and packaging infrastructure for the XNUVA Blockchain Project.

**Status: design foundation only — not a working or qualified builder.**

Denzuve Transition Release 1 is the intended reference implementation. Subsequent adoption by the Aurzola (AUZV), Sestovi (SEZQ), Asveru (ASVR) and Duprezo (DPZE) projects requires independent qualification. No consensus, wallet, monetary policy or network activation changes are in scope.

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
