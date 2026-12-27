<!-- github-profile-readme -->
# Magzhan Amandykov

Systems and security engineer in Astana, Kazakhstan. Applied cryptography,
Windows internals, tamper-evident logs, detection engineering.

<a href="https://t.me/Amandykovxd"><img src="assets/telegram.svg" alt="Telegram: @Amandykovxd" /></a>

<!-- New Year card, up for the holidays only -->
<p align="center"><img src="assets/newyear.svg" width="100%" alt="New Year card: a black-and-white pixel cat batting a gold bauble under a garland, a countdown to 2027, this year's contributions and public projects" /></p>

## qoima

<a href="https://github.com/qoima-wallet/qoima"><img src="assets/qoima-banner.svg" width="100%" alt="qoima: air-gapped Bitcoin signer and encrypted vault" /></a>

[**qoima-wallet/qoima**](https://github.com/qoima-wallet/qoima) is an
air-gapped Bitcoin signer and encrypted vault for the RP2350. It is my main
project, and I am in it for the long run: RP2350 firmware, an independent
audit and 1.0 come next, then Ethereum and multisig.

[![CI](https://github.com/qoima-wallet/qoima/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/qoima-wallet/qoima/actions/workflows/ci.yml)

- **Own cryptography:** SHA-2, RIPEMD-160, BLAKE2b, Argon2id, ChaCha20-Poly1305,
  secp256k1 and RFC 6979 ECDSA, implemented from the specifications; `no_std`,
  zero runtime dependencies.
- **Bitcoin:** BIP-32/39/84, descriptors, PSBT review that re-derives change from
  its own keys; signs end to end against Bitcoin Core on regtest.
- **Vault and transport:** PIN-locked storage for the seed and bank details
  (Argon2id, XChaCha20-Poly1305); BC-UR with fountain codes and its own QR
  encoder for the air gap.
- **Assurance:** 5,358 known-answer vectors, all 3,280 Wycheproof cases,
  property tests and 231M fuzz executions, differential against libsecp256k1,
  RustCrypto and rust-bitcoin; dudect timing checks; verification reports in PDF.
- **Transparency:** [tlog-rs](https://github.com/qoima-wallet/tlog-rs), in the
  same organization, is the log that signed firmware releases will go into.

## Other projects

| Project | What it is |
|---|---|
| [**anticheat**](https://github.com/amandykovxd/anticheat) [![build-and-test](https://github.com/amandykovxd/anticheat/actions/workflows/windows-build.yml/badge.svg?branch=main&event=push)](https://github.com/amandykovxd/anticheat/actions/workflows/windows-build.yml) | Telemetry-first anti-cheat for Windows games: WDM process, thread, image-load and handle callbacks; Ed25519-signed module manifests with Authenticode checks; hash-chained evidence with remote anchoring. Releases signed with Sigstore, with SLSA provenance. C, C++. |
| [**tlog-rs**](https://github.com/qoima-wallet/tlog-rs) [![CI](https://github.com/qoima-wallet/tlog-rs/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/qoima-wallet/tlog-rs/actions/workflows/ci.yml) | Append-only Merkle transparency log: RFC 6962/9162 proofs byte-identical to the transparency-dev vectors, C2SP signed checkpoints, witness cosignatures with quorum policies, crash-safe storage. Rust. |
| [**sigmaduck**](https://github.com/amandykovxd/sigmaduck) [![CI](https://github.com/amandykovxd/sigmaduck/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/sigmaduck/actions/workflows/ci.yml) | Sigma rules compiled to DuckDB SQL for hunting over JSONL and Parquet. All 3,163 rules in SigmaHQ's `rules/` compile, aggregations and correlations included. Python. |
| [**movecheck**](https://github.com/amandykovxd/movecheck) [![CI](https://github.com/amandykovxd/movecheck/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/movecheck/actions/workflows/ci.yml) | Server-side validation for multiplayer games: clock-drift speedhack detection, movement bounds, GCRA fire-rate limits that tolerate reordered packets. C99, zero allocations, bit-identical across platforms, fuzzed. |
| [**memward**](https://github.com/amandykovxd/memward) [![CI](https://github.com/amandykovxd/memward/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/memward/actions/workflows/ci.yml) | Client-side anti-tamper for Unity: masked values that catch memory edits, HMAC-signed saves with rollback detection, server-referenced speedhack checks. C#, UPM package. |

## Toolbox

**Cryptography:** secp256k1 · ECDSA (RFC 6979) · Ed25519 · Argon2id · ChaCha20-Poly1305 · SHA-2 · Merkle trees · Wycheproof<br />
**Systems:** RP2350 (`no_std` Rust) · WDK · WinAPI · Authenticode · CMake<br />
**Assurance:** threat modeling · libFuzzer/ClusterFuzzLite · differential testing · sanitizers · CodeQL · Sigstore/SLSA<br />
**Languages:** Rust · C · C++ · C# · Python · SQL<br />
**Data:** DuckDB · Parquet · SQLite · PostgreSQL
