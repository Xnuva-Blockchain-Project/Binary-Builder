# Architecture

Proposed lifecycle: validate profile → resolve exact source and dependency pins → provision isolated workspace → configure → compile → test → stage artifacts → verify provenance and reproducibility → review → separately authorise release.

The core must not contain coin-specific consensus logic. Profiles declare source repository, exact commit, build options, dependency identities, expected binaries and target support. Platform adapters encapsulate toolchain and packaging differences. Denzuve is the first reference; start with Linux x86-64, then Windows x64. Linux ARM64, macOS Intel and Apple Silicon are candidates, not promised targets. Additional architectures require compatibility evidence. See the [platform roadmap](platform-roadmap.md) for the expanded target, distribution and packaging matrix; no roadmap entry grants release support.

Use CMake and existing qualified depends infrastructure. Keep RandomX and localisation pins traceable. Never silently substitute dependencies, disable required tests, modify source or publish artifacts. Build in a disposable directory, without production wallet data or credentials. Separate unsigned reproducible artifacts from signing and publication.

Experimental native Linux implementation begins now against a pinned Denzuve development baseline. Release packaging and approval remain gated by functional and regression qualification. No production services or coin repositories are modified by this foundation.
