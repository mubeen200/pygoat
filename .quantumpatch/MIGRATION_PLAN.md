# QuantumPatch — Post-Quantum Migration Plan

- **Repository:** https://github.com/mubeen200/pygoat
- **Compliance profile:** NIST_PQC · data shelf-life 15 years
- **Quantum readiness:** 44.0 → 100.0

## Wave 1

| | Algorithm | Location | Risk | Target | Tier |
|---|---|---|---|---|---|
| 🟠 | MD5 | `dockerized_labs/crypto_failure_lab/app.py:38` | 60 | Argon2id or bcrypt | tier_1_auto |
| 🟠 | MD5 | `dockerized_labs/broken_auth_lab/app.py:103` | 56 | SHA-256 | tier_1_auto |
| 🟡 | MD5 | `dockerized_labs/crypto_failure_lab/app.py:9` | 40 | Argon2id | tier_1_auto |
| 🟡 | SHA-1 | `dockerized_labs/crypto_failure_lab/app.py:16` | 40 | SHA-256 | tier_1_auto |
| 🟡 | SHA-1 | `dockerized_labs/crypto_failure_lab/app.py:25` | 32 | Argon2id | tier_1_auto |
| 🟢 | Weak-PRNG | `dockerized_labs/auth_failure_lab/app.py:99` | 17 | secrets (secrets.randbelow or cryptographically secure PRNG) | tier_1_auto |

