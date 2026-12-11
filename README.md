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
(2022–2025). Software engineer at **NT Chat**.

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
<!-- PROJECTS:END -->

### Open source contributions

- **osquery:** [Mask secret flag values in `osquery_flags`](https://github.com/osquery/osquery/pull/9390).
  The `osquery_flags` table returned AWS credentials in plaintext. This PR adds
  a secret marker for flags and updates the AWS logging docs.

### Toolbox

**Systems:** C11 · C++ · Windows internals (WDK, WinAPI) · CMake · Linux/macOS process APIs<br />
**Security:** threat modeling · fuzzing (libFuzzer, ClusterFuzzLite) · sanitizers · CodeQL · Sigstore/SLSA · Ed25519 · secure log design<br />
**Backend & data:** Python · SQL (PostgreSQL, SQLite) · Docker · GitHub Actions<br />
**Product work:** TypeScript · PHP · production web and mobile apps

<p align="center"><sub>Open to work on game security, detection engineering, and systems-level tooling.</sub></p>
