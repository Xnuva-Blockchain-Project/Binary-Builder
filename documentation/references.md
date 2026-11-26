# Technical references

- [Wallet-Builder by flyinghuman](https://github.com/flyinghuman/Wallet-Builder), [original script at reviewed blob](https://github.com/flyinghuman/Wallet-Builder/blob/master/build-wallets.sh), blob a457da2ff6aefd2ed0794e852045600dca022fcd. General concepts: configurable source, parallel build, per-platform compilation and packaging. No licence was evident at review; no code copied.
- [Denzuve pinned experimental source](https://github.com/Xnuva-Blockchain-Project/Denzuve/tree/adc7ac500b4025b23b854157d423b8a13b349972/taox-core): CMake and native dependency infrastructure, inherited Bitcoin Core MIT attribution retained in source.
- [Bitcoin Core](https://github.com/bitcoin/bitcoin): upstream build infrastructure and reproducibility reference.

The initial adapter uses host-installed dependencies; dependency pinning, independent reproducibility, cross-compilation, packaging and release signing remain unimplemented. The pinned Denzuve baseline has outstanding regression failures. No mainnet activation or release approval.
