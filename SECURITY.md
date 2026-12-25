# Security and privacy

OpenStockFlow is intended for a single trusted user on their own computer. The local HTTP server has no user authentication, encryption at rest, TLS, rate limiting or role-based access. Do not expose it to LAN, public internet, a reverse proxy, or shared hosting. A process or other user with access to the same computer can potentially read or modify data.

Native operation binds 127.0.0.1. Docker mode binds inside the container for port forwarding; only publish to host loopback (the supplied Compose configuration does this). Do not attach the container to untrusted networks. Docker health checks are not security audits.

## Current controls

- Exact Host and local Origin checks plus per-process write token.
- Parameterized SQL, input validation, bounded HTTP bodies, request socket timeout.
- Transactional inventory writes, atomic import, no blind overwrites on backup.
- Safe DOM text rendering, CSP, clickjacking and sniffing protections, no external scripts.
- CSV formula defense for untrusted text fields; still inspect exported files before sharing.
- Local database and no telemetry, external APIs, or cloud sync.

Keep database files and backups private. Do not enter sensitive customer records. Use synthetic demo data in issues, screenshots, and tests. Back up before updates and verify backups separately.

## Reporting

After publication, enable GitHub private vulnerability reporting for the repository. Report through that channel with a synthetic reproduction and version. Until enabled, request a private route without posting exploitation details or data. No independent security assessment has been completed.

## Supported status

0.3.0 is an early release candidate. No maintained production/security support SLA is implied.
