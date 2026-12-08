# QuantumPatch — Post-Quantum Migration Plan

- **Repository:** https://github.com/mubeen200/pygoat
- **Compliance profile:** NIST_PQC · data shelf-life 10 years
- **Quantum readiness:** 47.5 → 100.0

## Wave 1

| | Algorithm | Location | Risk | Target | Tier |
|---|---|---|---|---|---|
| 🟠 | MD5 | `dockerized_labs/broken_auth_lab/app.py:103` | 54 | SHA-256 | tier_1_auto |
| 🟠 | MD5 | `dockerized_labs/crypto_failure_lab/app.py:38` | 54 | Argon2id or bcrypt | tier_1_auto |
| 🟠 | SHA-1 | `dockerized_labs/crypto_failure_lab/app.py:25` | 54 | SHA-256 / Argon2id | tier_1_auto |
| 🟡 | MD5 | `dockerized_labs/crypto_failure_lab/app.py:9` | 35 | Argon2id | tier_1_auto |
| 🟢 | Weak-PRNG | `dockerized_labs/auth_failure_lab/app.py:99` | 15 | secrets (Cryptographic PRNG / secrets.randbelow) | tier_1_auto |
| 🟢 | SHA-1 | `dockerized_labs/crypto_failure_lab/app.py:16` | 12 | SHA-256 | tier_1_auto |

