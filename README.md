<!-- github-profile-readme -->
<p align="center">
  <img src="assets/gojo-manga.gif" width="36%" alt="Animated manga-style Satoru Gojo" />
</p>

<h1 align="center">Magzhan Amandykov</h1>

<p align="center">
  <strong>Systems &amp; security engineer</strong> · Windows internals · game security · tamper-evident telemetry<br />
  Astana, Kazakhstan
</p>

<p align="center">
  <a href="https://kz.linkedin.com/in/magzhan-amandykov-1084a0334"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://t.me/Amandykovxd"><img src="https://img.shields.io/badge/Telegram-@Amandykovxd-26A5E4?style=flat-square&logo=telegram&logoColor=white" alt="Telegram" /></a>
</p>

I build security software that has to be correct under an adversary: a Windows
kernel driver and collectors for process-integrity telemetry, logs that make
tampering detectable, and the tooling around them: fuzzing, signed releases,
and integrations for game engines. BSc in Cybersecurity, Astana IT University
(2022–2025).

### Anticheat Telemetry

[**amandykovxd/anticheat**](https://github.com/amandykovxd/anticheat): open-source,
telemetry-first anti-cheat for Windows games.

[![build-and-test](https://github.com/amandykovxd/anticheat/actions/workflows/windows-build.yml/badge.svg?branch=main&event=push)](https://github.com/amandykovxd/anticheat/actions/workflows/windows-build.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/amandykovxd/anticheat/badge)](https://scorecard.dev/viewer/?uri=github.com/amandykovxd/anticheat)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/17747/badge)](https://www.bestpractices.dev/projects/17747)
[![Release](https://img.shields.io/github/v/release/amandykovxd/anticheat?style=flat-square)](https://github.com/amandykovxd/anticheat/releases/latest)
[![Stars](https://img.shields.io/github/stars/amandykovxd/anticheat?style=flat-square)](https://github.com/amandykovxd/anticheat/stargazers)

- **Kernel and user mode:** a WDM driver with process, thread, image-load and handle-access
  callbacks behind a versioned IOCTL ABI, plus a user-mode memory scanner. There
  are collectors for Windows, Linux and macOS.
- **Tamper-evident pipeline:** hash-chained JSONL logs, Ed25519-signed file
  manifests, nonce-bound collector attestation, a shipper and receiver with
  remote anchoring, and an offline verifier.
- **Engineering:** C11 and Python with 91 CTest cases on Windows. CI runs
  sanitizers, CodeQL, clang-tidy, cppcheck, MSVC `/analyze` and ClusterFuzzLite.
  Releases have Sigstore signatures and SLSA provenance.
- **Drop-in for games:** packages for Unreal Engine 5, Unity and Godot 4, and a
  Docker Compose receiver.
- **Security process:** a threat model, published advisories with a
  [write-up](https://amandykovxd.github.io/anticheat/posts/2026-12-08-three-receiver-vulnerabilities.html),
  and pull requests from outside contributors.

<!-- PROJECTS:START -->
### Game security libraries

| Project | What it does |
|---|---|
| [**movecheck**](https://github.com/amandykovxd/movecheck) [![CI](https://github.com/amandykovxd/movecheck/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/movecheck/actions/workflows/ci.yml) | Server-side checks for multiplayer games: speedhack (clock drift), movement and fire-rate validation. Plain C99, no allocations, deterministic across platforms, fuzzed. |
| [**memward**](https://github.com/amandykovxd/memward) [![CI](https://github.com/amandykovxd/memward/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/memward/actions/workflows/ci.yml) | Client-side anti-tamper for Unity: masked values that detect memory edits, HMAC-signed saves with rollback detection, a speedhack monitor. C#, UPM package. |

### Security and data tooling

| Project | What it does |
|---|---|
| [**sigmaduck**](https://github.com/amandykovxd/sigmaduck) [![CI](https://github.com/amandykovxd/sigmaduck/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/sigmaduck/actions/workflows/ci.yml) | Compiles Sigma detection rules to DuckDB SQL and hunts over JSONL/Parquet. 99.3% of SigmaHQ rules compile, and all 474 rules with official samples match them. Python. |
| [**tlog-rs**](https://github.com/amandykovxd/tlog-rs) [![CI](https://github.com/amandykovxd/tlog-rs/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amandykovxd/tlog-rs/actions/workflows/ci.yml) | Append-only Merkle transparency log: RFC 6962/9162 proofs, C2SP signed checkpoints, crash-safe storage. Proofs are byte-identical to the transparency-dev reference vectors. Rust. |
<!-- PROJECTS:END -->

### Toolbox

**Systems:** Windows internals (WDK, WinAPI) · CMake · Linux/macOS process APIs<br />
**Security:** threat modeling · fuzzing (libFuzzer, ClusterFuzzLite) · sanitizers · CodeQL · Sigstore/SLSA · Ed25519 · secure log design<br />
**Languages:** C · C++ · Rust · C# · Python · SQL<br />
**Data:** DuckDB · Parquet · PostgreSQL · SQLite · Docker · GitHub Actions<br />
**Product work:** TypeScript · PHP · production web and mobile apps

<p align="center"><sub>Open to work on game security, detection engineering, and systems-level tooling.</sub></p>
