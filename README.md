# Air-Gapped Local Tools by Jintao Studio

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![100% Offline](https://img.shields.io/badge/Network-Zero%20Cloud%20Upload-brightgreen.svg)](PRIVACY_ARCHITECTURE.md)
[![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-7--Day%20Free%20Trial-0078D4.svg)](https://apps.microsoft.com/detail/9N8MSZ0MBL5N)
[![itch.io Winter Sale](https://img.shields.io/badge/itch.io-Winter%20Sale%202026-FA5C5C.svg)](https://itch.io/s/251180/air-gapped-offline-tools-winter-sale-2026-50-off-2499-bundle)

**100% offline, zero-upload Windows desktop & browser utilities for everyday document/photo workflows and high-privacy security, legal, finance, clinical, and video teams whose files should never touch third-party cloud converters.**

> Every Windows desktop app runs inside an isolated local WebView2 sandbox (`https://p7app.local`) with strict Content-Security-Policy, zero telemetry, zero cloud accounts, a **7-Day Full Free Trial** on Microsoft Store, and **one-time perpetual ownership** — no recurring monthly SaaS subscriptions.

---

## Why Air-Gapped Local Processing?

Uploading tax PDFs, scanned IDs, company spreadsheets, Wireshark `.pcapng` traces, SWIFT MT940 bank statements, or 16-bit DICOM medical scans to free "online converters" creates immediate privacy, NDA, HIPAA, SOC 2, and GDPR exposure. Even worse, many free editors leave selectable text behind black boxes, strip leading zeros (`00482` → `482`) in Excel, or lock batch exports behind `$15–$30/mo` subscriptions.

**Jintao Studio** builds lightweight, deterministic local utilities that execute 100% in volatile RAM on your own machine:

- **Zero Cloud Uploads**: Verify in DevTools or firewall logs — zero outbound data transmissions.
- **Built-In 1-Click Synthetic Demo Sample**: Test every parser, compressor, redactor, and exporter in 3 seconds before opening any real file.
- **7-Day Full Free Trial + One-Time Perpetual Buyout**: Try the full unwatermarked desktop app free for 7 days on Microsoft Store, then own it forever for `$6.99–$29.99` once.

---

## Live Now on Microsoft Store (Windows 10/11 · Direct Links)

| Utility | Core Problem Solved | Pricing & Trial | Direct Store Links |
| :--- | :--- | :---: | :--- |
| **LedgerBridge Local** | Normalize OFX, QFX, QIF, SWIFT MT940 (`:62F:` balance proof) & EU/US CSV bank exports into a reconciled 3-sheet `.xlsx` / QuickBooks / Xero / YNAB ledger with zero bank logins | **7-Day Free Trial** · `$9.99` once | [![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-LIVE%20%2B%20Free%20Trial-0078D4.svg)](https://apps.microsoft.com/detail/9N8MSZ0MBL5N) · [itch.io](https://jintaoauto.itch.io/ledgerbridge-local) |
| **DicomClean Local** | 16-bit CT/MRI Hounsfield Window/Level viewer + 18-ID HIPAA/GDPR Safe Harbor scrubber + baked pixel blackout boxes + SHA-256 audit | **7-Day Free Trial** · `$12.99` once | [![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-LIVE%20%2B%20Free%20Trial-0078D4.svg)](https://apps.microsoft.com/detail/9NLMVDGHWHZX) · [itch.io](https://jintaoauto.itch.io/dicomclean-local) |
| **PacketClean Local** | Topology-preserving RFC-5737 IP/MAC remapping + equal-length HTTP credential scrubbing + automatic RFC-1071 checksum rebuild for Wireshark `.pcap`/`.pcapng` | **7-Day Free Trial** · `$11.99` once | [![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-LIVE%20%2B%20Free%20Trial-0078D4.svg)](https://apps.microsoft.com/detail/9N8S3XGD135L) · [itch.io](https://jintaoauto.itch.io/packetclean-local) |
| **SubCraft ASS Local** | 9:16 TikTok/Reels/Shorts UI safe-zone collision auditor + 1-click CPS auto-fixer + word-level `\kf` karaoke & bilingual `.ass` v4.00+ export | **7-Day Free Trial** · `$8.99` once | [![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-LIVE%20%2B%20Free%20Trial-0078D4.svg)](https://apps.microsoft.com/detail/9P7LSJ59F397) · [itch.io](https://jintaoauto.itch.io/subcraft-ass-local) |
| **Air-Gapped DevSecOps 4-in-1 Suite** | All-in-one offline secret scrubber bundle: PCAP/PCAPNG, HAR waterfall, Postman/OpenAPI & `.env`/K8s drift linter | **7-Day Free Trial** *(update in certification)* · `$29.99` once | [![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-LIVE-0078D4.svg)](https://apps.microsoft.com/detail/9P0KF3J24NBT) · [itch.io](https://jintaoauto.itch.io/air-gapped-devsecops-suite) |
| **RedactTable Local** | True 200 DPI pixel burn-in PDF redaction (zero selectable hidden text) + leading-zero-safe PDF table to `.xlsx`/CSV | **7-Day Free Trial** · `$9.99` once *(certification release)* | [Microsoft Store (`9NDPNT8G2T5D`)](https://apps.microsoft.com/detail/9NDPNT8G2T5D) · [itch.io](https://jintaoauto.itch.io/redacttable-local) |

---

## Everyday Windows 11 Offline Utilities (Microsoft Store Certification Wave · 7-Day Free Trial)

Built for high-frequency daily Windows tasks without cloud upload limits or recurring subscriptions — all submitted to Microsoft Store with **7-Day Full Free Trial** and one-time buyout:

| Utility | Core Workflow Solved Offline | Pricing & Trial | Microsoft Store ID |
| :--- | :--- | :---: | :--- |
| **PaperBind PDF Local** | Merge mixed PDFs & scanned JPG/PNGs, shrink under strict `<1 MB / <2 MB / <5 MB` portal caps (Never-Enlarge guarantee), split ranges to ZIP & wet-ink sign | **7-Day Free Trial** · `$6.99` once | [`9NTN6HLPH3V9`](https://apps.microsoft.com/detail/9NTN6HLPH3V9) |
| **SnapStep Studio Local** | Auto-renumbering `1-2-3` screenshot callouts, true destructive pixel-block redaction, scrolling capture stitcher & 1-click Step-Guide SOP PDF export | **7-Day Free Trial** · `$7.99` once | [`9NKTL4ZJWVK8`](https://apps.microsoft.com/detail/9NKTL4ZJWVK8) |
| **ZipVault Local** | Extract `.ZIP` / `.TAR.GZ` / `.TGZ` in RAM with storage treemap & Zip-Slip shield, purge `.DS_Store`/`__MACOSX`/`Thumbs.db` junk, WinZip AE-2 AES-256 encrypt & split 8/10/25 MB email parts | **7-Day Free Trial** · `$6.99` once | [`9N6D36868GXK`](https://apps.microsoft.com/detail/9N6D36868GXK) |
| **DupeSweep Local** | Streaming SHA-256 + 64-bit perceptual dHash duplicate & burst photo matcher, interactive disk treemap & reversible Quarantine-ZIP undo vault | **7-Day Free Trial** · `$6.99` once | [`9NKM35GGX68S`](https://apps.microsoft.com/detail/9NKM35GGX68S) |
| **SheetBind Local** | Batch-merge 50+ `.xlsx` & `.csv` files with header-drift alignment, split `1M+`-row sheets past Excel's limit, deduplicate & lock leading zeros (`00482`) / 20-digit IDs as text | **7-Day Free Trial** · `$6.99` once | [`9NXQJ8WQHFL1`](https://apps.microsoft.com/detail/9NXQJ8WQHFL1) |
| **PixelBatch Local** | Batch convert WebP/PNG/JPG/SVG offline, binary-search exact `<=100 KB / 200 KB / 500 KB` caps, upright-safe EXIF GPS scrubbing & multi-size Windows `.ICO` packager | **7-Day Free Trial** · `$6.99` once | [`9MVQFF98JV70`](https://apps.microsoft.com/detail/9MVQFF98JV70) |
| **GifClip Studio Local** | Trim & crop screen recordings into `<8 MB` / `<10 MB` 256-color GIFs with Floyd-Steinberg quantization or extract HD PNG frame bursts to ZIP | **7-Day Free Trial** · `$6.99` once | [`9NZ63C29WJLX`](https://apps.microsoft.com/detail/9NZ63C29WJLX) |

Additional standalone offline tools available on itch.io:
- **[HarScrub Local](https://jintaoauto.itch.io/harscrub-local)** — HAR 1.2 waterfall performance analyzer & deterministic Bearer/JWT/Cookie secret scrubber.
- **[ApiVault Local](https://jintaoauto.itch.io/apivault-local)** — Postman v2.1 / Insomnia / OpenAPI 3.0–3.1 secret extractor (`{{ENV_VAR}}`) & breaking-change contract diff.
- **[AtlasForge Local](https://jintaoauto.itch.io/atlasforge-local)** — MaxRects sprite sheet packer with 2px anti-bleed extrusion & 60 FPS onion-skin animator.

---

## Developer & Community Trial Evaluation (Official Microsoft Store Promo Codes)

Every live app above already includes a **7-Day Full Free Trial** directly on Microsoft Store with zero sign-up required.

If you are an **open-source maintainer, IT/security administrator, QA engineer, educator, or tech writer** who wants to evaluate the full permanent retail desktop edition for your workflow or write an independent bug report:

1. Open an issue in [Issues](https://github.com/jintao818/airgapped-local-tools/issues/new) with the title `[Trial Code Request] <App Name>` and briefly share your use case (e.g., offline DICOM de-identification, MT940 reconciliation, PCAP scrubbing, or 9:16 ASS captioning).
2. While our current evaluation batch lasts, we issue an **official single-use Microsoft Store Retail Promo Code** (`redeem.microsoft.com`) with zero strings attached.
3. **Compliance Policy**: Promo codes are strictly for legitimate technical evaluation and bug discovery. Leaving a Store rating or review is **100% optional and never required or incentivized** in exchange for a code.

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

---

## Free Browser Arcade & Puzzle Games (Play Directly In Browser · Zero Installs)

Jintao Studio also publishes original HTML5 Canvas strategy & puzzle games playable completely free in the browser (featured in **itch.io AI Browser Game Jam 6** & **Decade Jam**):

- **[HexaBolt Unscrew](https://jintaoauto.itch.io/hexabolt-unscrew)** — Layered mechanical bolt-sorting puzzle with solver-verified fair difficulty.
- **[BastionGrid](https://jintaoauto.itch.io/bastiongrid)** — Tactical turret-merge roguelite tower defense.
- **[PrismShot](https://jintaoauto.itch.io/prismshot)** — 360-degree precision peg-clearing physics arcade.
- **[RelicMerge Bastion](https://jintaoauto.itch.io/relicmerge-bastion)** — Oasis fortress 2D merge defense roguelite.

---

## Security & Zero-Upload Architecture

See [PRIVACY_ARCHITECTURE.md](PRIVACY_ARCHITECTURE.md) for our threat model, Content-Security-Policy enforcement, local virtual-host WebView2 isolation, and third-party MIT/Apache-2.0 dependency policy.

## License

The companion verification scripts and documentation in this repository are released under the [MIT License](LICENSE).
