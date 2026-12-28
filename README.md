# Air-Gapped Local Tools by Jintao Studio

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![100% Offline](https://img.shields.io/badge/Network-Zero%20Cloud%20Upload-brightgreen.svg)](PRIVACY_ARCHITECTURE.md)
[![Windows Desktop](https://img.shields.io/badge/Microsoft%20Store-Windows%2010%2F11-0078D4.svg)](https://apps.microsoft.com/detail/9P0KF3J24NBT)
[![itch.io Winter Sale](https://img.shields.io/badge/itch.io-Winter%20Sale%202026-FA5C5C.svg)](https://itch.io/s/251180/air-gapped-offline-tools-winter-sale-2026-30-off)

**100% offline, zero-upload local desktop & browser utilities for security engineers, paralegals, accountants, clinicians, and video editors whose files can never legally or safely touch third-party cloud converters.**

> Every desktop app runs in an isolated local WebView2 / browser sandbox with strict Content-Security-Policy (`connect-src 'none'` / local-only), zero telemetry, zero account sign-in, and one-time perpetual ownership — no recurring SaaS subscriptions.

---

## Why Air-Gapped Local Processing?

Uploading confidential PDFs, Wireshark `.pcapng` traces, HAR session captures, SWIFT MT940 bank statements, or 16-bit DICOM medical scans to free "online converters" creates immediate NDA, HIPAA, SOC 2, and GDPR exposure. Even worse, many free editors leave hidden text layers behind black rectangles or corrupt leading zeros in financial account IDs.

**Jintao Studio** builds lightweight, deterministic local utilities that execute 100% in volatile RAM on your own machine:

- **Zero Cloud Uploads**: Verify in DevTools or firewall logs — zero outbound data transmissions.
- **Post-Export Binary Verification**: Automated second-pass re-parsing proves zero redacted text, PHI tags, or secrets survive in exported files (with SHA-256 Audit Certificates).
- **One-Time Perpetual License**: Pay once on Microsoft Store or itch.io — beats `$180–$1,200/yr` SaaS subscriptions.

---

## Product Catalog (2026 Offline Suite)

| Utility | Core Problem Solved | Format Support | Where to Get It |
| :--- | :--- | :--- | :--- |
| **Air-Gapped DevSecOps 4-in-1 Suite** | All-in-one offline secret scrubber bundle: PCAP/PCAPNG, HAR waterfall, Postman/OpenAPI & `.env`/K8s drift linter | `.pcap`, `.pcapng`, `.har`, OpenAPI 3.0/3.1, Postman v2.1, `.env`, K8s YAML | [Microsoft Store (`9P0KF3J24NBT`)](https://apps.microsoft.com/detail/9P0KF3J24NBT) · [itch.io](https://jintaoauto.itch.io/air-gapped-devsecops-suite) |
| **RedactTable Local** | True 200 DPI pixel burn-in PDF redaction (eliminates copy-paste text leaks) + leading-zero-safe PDF table to `.xlsx`/CSV | `.pdf` → clean `.pdf`, `.xlsx`, `.csv`, SHA-256 audit | [Microsoft Store (`9NDPNT8G2T5D` · 7-Day Free Trial)](https://apps.microsoft.com/detail/9NDPNT8G2T5D) · [itch.io](https://jintaoauto.itch.io/redacttable-local) |
| **LedgerBridge Local** | Normalize heterogeneous bank exports into one reconciled, duplicate-free 3-sheet Excel / QuickBooks / Xero / YNAB ledger with zero bank logins | OFX 1.x/2.x, QFX, QIF, SWIFT MT940 (`:62F:` check), EU/US CSV | [Microsoft Store (`9N8MSZ0MBL5N` · 7-Day Free Trial)](https://apps.microsoft.com/detail/9N8MSZ0MBL5N) · [itch.io](https://jintaoauto.itch.io/ledgerbridge-local) |
| **DicomClean Local** | 16-bit CT/MRI Hounsfield Window/Level viewer + 18-ID HIPAA/GDPR Safe Harbor scrubber + baked pixel blackout boxes | `.dcm` (DICOM Part 10) → clean `.dcm`, PNG, SHA-256 audit | [Microsoft Store (`9NLMVDGHWHZX` · 7-Day Free Trial)](https://apps.microsoft.com/detail/9NLMVDGHWHZX) · [itch.io](https://jintaoauto.itch.io/dicomclean-local) |
| **PacketClean Local** | Topology-preserving RFC-5737 IP/MAC remapping + equal-length HTTP credential scrubbing + RFC-1071 checksum rebuild | `.pcap`, `.pcapng` → checksum-valid `.pcap` + Audit ZIP | [Microsoft Store (`9N8S3XGD135L` · 7-Day Free Trial)](https://apps.microsoft.com/detail/9N8S3XGD135L) · [itch.io](https://jintaoauto.itch.io/packetclean-local) |
| **SubCraft ASS Local** | 9:16 TikTok/Reels/Shorts safe-zone collision auditor + 1-click CPS auto-fixer + word-level `\kf` karaoke & bilingual `.ass` export | `.srt`, `.vtt` → `.ass` v4.00+, `.srt`, `.vtt` | [Microsoft Store (`9P7LSJ59F397` · 7-Day Free Trial)](https://apps.microsoft.com/detail/9P7LSJ59F397) · [itch.io](https://jintaoauto.itch.io/subcraft-ass-local) |
| **HarScrub Local** | HAR 1.2 waterfall performance analyzer + deterministic Bearer/JWT/Cookie/API-Key scrubber + Diff certificate | `.har` → clean `.har` + Audit JSON | [itch.io](https://jintaoauto.itch.io/harscrub-local) |
| **ApiVault Local** | Extract hardcoded secrets into `{{ENV_VAR}}` + semantic breaking-change diff across OpenAPI & Postman versions | Postman v2.1, Insomnia v4, OpenAPI 3.0/3.1 | [itch.io](https://jintaoauto.itch.io/apivault-local) |
| **AtlasForge Local** | MaxRects sprite sheet packer with 2px anti-bleed extrusion + 60 FPS onion-skin animator for PixiJS v8 / Phaser 4 / Aseprite | PNG/WebP → Sprite Atlas + JSON/CSS | [itch.io](https://jintaoauto.itch.io/atlasforge-local) |

---

## Free Open-Source Companion CLI (`scripts/verify_zero_leak.py`)

We ship a **free, zero-dependency Python 3 standard-library CLI** right in this repository so you can audit files locally in CI or air-gapped jump boxes before sharing them externally:

```bash
# 1. Audit a .har capture for surviving Authorization, Cookie, JWT, or API key headers
python scripts/verify_zero_leak.py har path/to/capture.har

# 2. Verify a SWIFT MT940 bank statement (:60F: opening + :61: entries == :62F: closing balance)
python scripts/verify_zero_leak.py mt940 path/to/statement.sta

# 3. Scan a .env or YAML file for high-entropy secrets / private keys before committing
python scripts/verify_zero_leak.py env path/to/.env
```

Need visual inspection, interactive redaction, RFC-5737 IP/MAC remapping with checksum rebuild, 16-bit DICOM windowing, or 200 DPI PDF pixel burn-in? Grab the standalone desktop apps above.

---

## Free Browser Arcade Games (Play Directly Offline / In Browser)

Jintao Studio also publishes original HTML5 strategy & puzzle games playable free in the browser with zero installs:

- **[HexaBolt Unscrew](https://jintaoauto.itch.io/hexabolt-unscrew)** — Layered mechanical bolt-sorting puzzle with solver-verified fair difficulty.
- **[BastionGrid](https://jintaoauto.itch.io/bastiongrid)** — Tactical turret-merge roguelite tower defense.
- **[PrismShot](https://jintaoauto.itch.io/prismshot)** — 360-degree precision peg-clearing physics arcade.
- **[RelicMerge Bastion](https://jintaoauto.itch.io/relicmerge-bastion)** — Oasis fortress 2D merge defense roguelite.

---

## Security & Zero-Upload Architecture

See [PRIVACY_ARCHITECTURE.md](PRIVACY_ARCHITECTURE.md) for our threat model, Content-Security-Policy enforcement, local virtual-host WebView2 isolation, and third-party MIT/Apache-2.0 dependency policy.

## License

The companion verification scripts and documentation in this repository are released under the [MIT License](LICENSE).
