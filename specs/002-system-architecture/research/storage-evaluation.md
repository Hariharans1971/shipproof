# SPEC-002 Phase A.1: Private Object Storage Reassessment (`ADR-005` Proposed)

**Primary Local Recommendation:** **SeaweedFS** (`Apache-2.0`) with **RustFS** (`Apache-2.0`) as secondary fallback.
**Primary Production Recommendation:** **Cloudflare R2** (for zero-egress Passport/trace downloads) with **AWS S3** as fallback when enterprise KMS/residency requires AWS.
*(MinIO Community is excluded due to upstream archival in early 2026 + `AGPLv3`; Garage is excluded due to `AGPLv3` network copyleft. Selection is based on operational maturity, S3 compatibility, and maintenance—not license alone.)*

| Criterion | SeaweedFS (Local Primary) | RustFS (Local Fallback) | Garage | MinIO (Archived) | Cloudflare R2 (Prod Primary) | AWS S3 (Prod Fallback) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **License & Status** | `Apache-2.0`, Active/Mature | `Apache-2.0`, Active/Newer | `AGPLv3`, Stable | `AGPLv3`, **Archived (2026)** | Proprietary Managed | Proprietary Managed |
| **S3 API & Presigned URLs** | S3 Gateway supports presigned GET/PUT | S3-compatible presigned URLs | S3-compatible | S3-compatible | S3-compatible (`boto3`) | Canonical S3 (`boto3`) |
| **Multipart & Checksums** | Supported | Supported | Supported | Supported | Supported (S3 v4 + SHA-256) | Full S3 + SHA-256 |
| **Private Buckets & Encryption** | Private buckets + SSE | Private buckets + SSE | Private buckets | Private buckets | Private by default + SSE | Private + KMS/SSE |
| **Lifecycle & Versioning** | TTL/volume expiry + versioning | Basic lifecycle/versioning | Basic | Mature | Lifecycle rules + versioning | Full lifecycle/Glacier/legal hold |
| **Docker & Resource Fit** | Official Docker; moderate RAM | Lightweight single binary | Lightweight | Deprecated | Managed (N/A) | Managed (N/A) |
| **Backup/Restore & Ops** | Volume/filer backup; moderate ops | Newer ecosystem; test in `SPEC-004` | Geo-distributed ops | Unmaintained | Managed durability | Managed durability + cross-region |

**Fallback Conditions:** If SeaweedFS exhibits S3 presigned-URL host-header or lifecycle quirks in `SPEC-004`/`010`, test RustFS; if enterprise compliance requires AWS KMS/Object Lock, route `ADR-005` production target to AWS S3 via `boto3` endpoint config. `ADR-005` remains **`Proposed`**.
