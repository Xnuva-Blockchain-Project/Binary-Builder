# Qualification gates

All gates are mandatory where applicable; missing evidence blocks release.

1. Review exact source commit, clean source tree, dependency pins, licences and compiler/SDK versions.
2. Build in isolated environments with explicit error handling and expected artifact checks.
3. Execute registered regression tests and investigate failures or skips; never silently disable required tests.
4. Validate target-native startup, wallet accounting and recovery, P2P block acceptance, RandomX mining and treasury integration where applicable, historical compatibility and sustained operation per Golden Standard Handbook.
5. Verify platform package installation, binary versions, SHA-256 checksums and independent reproducibility of unsigned artifacts. Record any differences and resolve or explicitly review them.
6. Preserve build commands, logs, manifests, test outcomes and signed provenance; review signing and publication separately.
7. Require explicit release approval. No automatic mainnet activation.

Builder tests do not substitute for cryptocurrency qualification. Current status: NOT QUALIFIED.
