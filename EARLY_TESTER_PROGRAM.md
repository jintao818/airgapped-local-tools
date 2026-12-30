# Early-Tester Program — Official Microsoft Store Evaluation Codes

Every LIVE Jintao Studio desktop app on Microsoft Store already includes a **full, unwatermarked 7-Day Free Trial** with zero account registration.

In addition, we allocate **8 official single-use Microsoft Store lifetime evaluation codes per LIVE app (`40` GitHub slots across 5 LIVE apps, out of our `125`-code release pool)** for technical practitioners who want to stress-test our local parsers and report Windows 10/11 edge cases.

## Eligible LIVE Microsoft Store Apps

| App | Product ID | Direct Store Link (Instant 7-Day Free Trial) | GitHub Code Slots |
| :--- | :---: | :--- | :---: |
| **Air-Gapped DevSecOps Suite** | `9P0KF3J24NBT` | https://apps.microsoft.com/detail/9P0KF3J24NBT | `8` |
| **LedgerBridge Local** | `9N8MSZ0MBL5N` | https://apps.microsoft.com/detail/9N8MSZ0MBL5N | `8` |
| **DicomClean Local** | `9NLMVDGHWHZX` | https://apps.microsoft.com/detail/9NLMVDGHWHZX | `8` |
| **PacketClean Local** | `9N8S3XGD135L` | https://apps.microsoft.com/detail/9N8S3XGD135L | `8` |
| **SubCraft ASS Local** | `9P7LSJ59F397` | https://apps.microsoft.com/detail/9P7LSJ59F397 | `8` |

## Why We Never Post Raw Codes Publicly

Automated bots scrape public GitHub pages and consume single-use Microsoft Store 25-character tokens within seconds. Issuing codes **1-on-1** ensures every license reaches a real Windows user testing real workflows.

## Strict Zero-Quid-Pro-Quo Policy (Microsoft Store Policy 10.1)

- Evaluation codes are provided **with zero strings attached**.
- Leaving a Microsoft Store rating or review is **100% optional** and is **never** required, expected, or incentivized in exchange for a code.
- If you encounter a malformed `.pcapng`, `.har`, `.mt940`, `.dcm`, or `.ass` edge case, please open a bug report with a sanitized/synthetic reproducer so we can patch it.

## How to Redeem Once Issued

1. Open your single-use `https://redeem.microsoft.com/...` link while signed into your Microsoft account (or open **Microsoft Store** on Windows 10/11 -> click your profile icon -> **Redeem code or gift cards**).
2. Install the signed desktop package directly from the app's Microsoft Store page (`ms-windows-store://pdp/?productid=<PRODUCT_ID>`).
3. Click **Load Demo Sample** inside the app to verify the 100% offline pipeline immediately before loading your own files.
