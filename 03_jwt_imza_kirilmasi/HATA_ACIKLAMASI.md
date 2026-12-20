# Senaryo 03 — Çapraz Dosya AST İmza Kırılması (`verify_jwt`)

## Bu Klasördeki Problem Nedir?
- **PR A (`agent-s3/jwt-audience-param`):** `token_service.py` içinde `verify_jwt(token)` imzasını zorunlu `audience` parametresi alacak şekilde `verify_jwt(token, audience)` yapar.
- **PR B (`cand-s3/express-checkout`):** Farklı bir dosyada (`checkout.py`) `verify_jwt(token)` fonksiyonunu hâlâ **1 argümanla** çağırır.

## Neden Git Kaçırır?
- İki ajan farklı dosyalara dokunur → Git `merge-tree` temiz çıkar.

## GADAgent-Gate Ne Yakalar?
- Karar: **`HITL_TECH_LEAD_REQUIRED`** (`CROSS_FILE_SEMANTIC_SIGNATURE_CONFLICT` — 2 kırık çağrı satırı).
