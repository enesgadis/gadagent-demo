# Senaryo 05 — Sert Git Merge Çakışması (Aynı Satır / Aynı Fonksiyon)

## Bu Klasördeki Problem Nedir?
- **PR A (`agent-s5/jwt-audience`):** `token_service.py` içindeki `verify_jwt` satırlarını `audience` ekleyecek şekilde değiştirir.
- **PR B (`cand-s5/jwt-ttl`):** Aynı dosyanın **aynı satırlarını** `max_age` ekleyecek şekilde değiştirir.

## Beklenen Kapı Sonucu
- Git `merge-tree` doğrudan kırmızı çakışma üretir + aynı sembol çarpışması (`verify_jwt`).
- Karar: **`HITL_TECH_LEAD_REQUIRED`**.
