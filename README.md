<!-- github-profile-readme -->
<p align="center">
  <img src="assets/gojo-manga.gif" width="36%" alt="Animated manga-style Satoru Gojo" />
</p>

<h1 align="center">Magzhan Amandykov</h1>

<p align="center">
  Windows internals · game security · applied cryptography · tamper-evident logs · detection engineering<br />
  Astana, Kazakhstan
</p>

<p align="center">
  <a href="https://t.me/Amandykovxd"><img src="https://img.shields.io/badge/Telegram-@Amandykovxd-26A5E4?style=flat-square&logo=telegram&logoColor=white" alt="Telegram" /></a>
</p>

Kernel callbacks, hash chains, Merkle proofs and fuzzers. Everything here is
written to hold up when the other side is actively trying to break it.

### Anticheat Telemetry

[**amandykovxd/anticheat**](https://github.com/amandykovxd/anticheat): telemetry-first
anti-cheat for Windows games.

[![build-and-test](https://github.com/amandykovxd/anticheat/actions/workflows/windows-build.yml/badge.svg?branch=main&event=push)](https://github.com/amandykovxd/anticheat/actions/workflows/windows-build.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/amandykovxd/anticheat/badge)](https://scorecard.dev/viewer/?uri=github.com/amandykovxd/anticheat)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/17747/badge)](https://www.bestpractices.dev/projects/17747)
[![Release](https://img.shields.io/github/v/release/amandykovxd/anticheat?style=flat-square)](https://github.com/amandykovxd/anticheat/releases/latest)

- **Kernel:** WDM driver with process, thread, image-load and `ObRegisterCallbacks`
  handle-access callbacks behind a versioned IOCTL ABI.
- **User mode:** memory scanner, PE parsing, Ed25519-signed module manifests with
  Authenticode and catalog publisher checks (`WinVerifyTrust`, `CryptCATAdmin*`).
- **Evidence:** hash-chained JSONL, nonce-bound collector attestation, a shipper
  and receiver with remote anchoring, an offline verifier.
- **Assurance:** 109 CTest cases on Windows, sanitizers, CodeQL, clang-tidy,
  cppcheck, MSVC `/analyze`, ClusterFuzzLite; releases signed with Sigstore and
  shipped with SLSA provenance. Advisories are public, with a
  [write-up](https://amandykovxd.github.io/anticheat/posts/2026-12-08-three-receiver-vulnerabilities.html).
- **Engines:** drop-in packages for Unreal Engine 5, Unity and Godot 4.

### qoima

[**qoima-wallet/qoima**](https://github.com/qoima-wallet/qoima): air-gapped Bitcoin
signer and encrypted vault for an RP2350 board. Pre-release.

[![CI](https://github.com/qoima-wallet/qoima/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/qoima-wallet/qoima/actions/workflows/ci.yml)

- **Own cryptography:** SHA-2, RIPEMD-160, BLAKE2b, Argon2id, ChaCha20-Poly1305,
  secp256k1 and RFC 6979 ECDSA from the specs; `no_std`, zero runtime dependencies.
- **Bitcoin:** BIP-32/39/84, descriptors, PSBT review that re-derives change from
  its own keys; signs end to end against Bitcoin Core on regtest.
- **Assurance:** 3,379 official vectors, all 3,280 Wycheproof cases, differential
  tests and 117M fuzz executions against libsecp256k1, RustCrypto and
  rust-bitcoin; dudect timing checks.

<!-- PROJECTS:START -->
### Game security libraries

| Project | What it does |
|---|---|
| [**movecheck**](https://github.com/amandykovxd/movecheck) [![CI](https://github.com/amandykovxd/movecheck/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/movecheck/actions/workflows/ci.yml) | Server-side validation for multiplayer games: clock-drift speedhack detection, movement bounds, GCRA fire-rate limits that tolerate reordered packets. C99, zero allocations, bit-identical across platforms, fuzzed. |
| [**memward**](https://github.com/amandykovxd/memward) [![CI](https://github.com/amandykovxd/memward/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/memward/actions/workflows/ci.yml) | Client-side anti-tamper for Unity: masked values that catch memory edits, HMAC-signed saves with rollback detection, server-referenced speedhack checks, reporting into the anticheat receiver. C#, UPM package. |

### Security and data tooling

| Project | What it does |
|---|---|
| [**sigmaduck**](https://github.com/amandykovxd/sigmaduck) [![CI](https://github.com/amandykovxd/sigmaduck/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/sigmaduck/actions/workflows/ci.yml) | Sigma rules → DuckDB SQL, hunting over JSONL/Parquet. 99.3% of SigmaHQ compiles, including `count() by … > N` aggregations; every rule with official samples matches them. Python. |
| [**tlog-rs**](https://github.com/qoima-wallet/tlog-rs) [![CI](https://github.com/qoima-wallet/tlog-rs/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/qoima-wallet/tlog-rs/actions/workflows/ci.yml) | Append-only Merkle transparency log: RFC 6962/9162 proofs byte-identical to the transparency-dev vectors, C2SP signed checkpoints, witness cosignatures with quorum policies, crash-safe storage. Rust. |
<!-- PROJECTS:END -->

### Toolbox

**Systems:** WDK · WinAPI · Authenticode · CMake · Linux/macOS process APIs · RP2350 (`no_std` Rust)<br />
**Security:** threat modeling · libFuzzer/ClusterFuzzLite · sanitizers · CodeQL · Sigstore/SLSA · Ed25519 · secp256k1 · Argon2id · Merkle trees<br />
**Languages:** C · C++ · Rust · C# · Python · SQL<br />
**Data:** DuckDB · Parquet · SQLite · PostgreSQL
