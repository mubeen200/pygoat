# QuantumPatch — Post-Quantum Migration Plan

- **Repository:** https://github.com/mubeen200/pygoat
- **Compliance profile:** NIST_PQC · data shelf-life 15 years
- **Quantum readiness:** 47.3 → 100.0

## Wave 1

| | Algorithm | Location | Risk | Target | Tier |
|---|---|---|---|---|---|
| 🟠 | SHA-1 | `dockerized_labs/crypto_failure_lab/app.py:25` | 60 | Argon2id | tier_1_auto |
| 🟡 | MD5 | `dockerized_labs/broken_auth_lab/app.py:103` | 44 | SHA-256 | tier_1_auto |
| 🟡 | MD5 | `dockerized_labs/crypto_failure_lab/app.py:38` | 40 | Argon2id | tier_1_auto |
| 🟡 | MD5 | `dockerized_labs/crypto_failure_lab/app.py:9` | 40 | Argon2id | tier_1_auto |
| 🟡 | SHA-1 | `dockerized_labs/crypto_failure_lab/app.py:16` | 23 | SHA-256 | tier_1_auto |
| 🟢 | Weak-PRNG | `dockerized_labs/auth_failure_lab/app.py:99` | 17 | secrets.randbelow or NIST SP 800-90A DRBG | tier_1_auto |

