# Zero-Upload Privacy Architecture

All Jintao Studio desktop & local-browser utilities are engineered around four non-negotiable guarantees:

1. **Zero External Network Calls (`connect-src 'none'` / Local Virtual Host)**
   - Desktop `.msix` packages run inside an isolated Microsoft Edge WebView2 host mapped exclusively to `https://p7app.local` (backed by local read-only installation assets).
   - Standalone itch.io offline bundles ship with strict Content-Security-Policy headers blocking outbound `fetch`, `XHR`, WebSockets, and third-party script/font CDNs.

2. **Volatile RAM Processing**
   - PDFs, `.pcap`/`.pcapng` traces, `.har` captures, `.dcm` medical slices, bank ledgers, and subtitle tracks are parsed in local memory using deterministic pure TypeScript parsers and standard MIT libraries (`fflate`, `pdfjs-dist`, `lucide`).
   - Closing the window immediately releases loaded file buffers.

3. **Automated Post-Export Verification**
   - Security and compliance tools (`RedactTable Local`, `DicomClean Local`, `PacketClean Local`, `HarScrub Local`, `ApiVault Local`) automatically re-parse exported binary or JSON artifacts after scrubbing and emit a deterministic SHA-256 Audit Certificate proving zero redacted tokens, text strings, or PHI tags survive.

4. **Permissive Open-Source Dependency Hygiene**
   - Only commercially clean `MIT`, `Apache-2.0`, `ISC`, `BSD-3-Clause`, and `Unlicense` packages are bundled. Every release includes `THIRD-PARTY-NOTICES.txt`.
