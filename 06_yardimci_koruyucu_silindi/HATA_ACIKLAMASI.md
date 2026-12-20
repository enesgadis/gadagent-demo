# Senaryo 06 — Yardımcı Fonksiyondan İç Yetki Kontrolü Kaldırıldı

## Bu Klasördeki Problem Nedir?
- **Başlangıç (`main`):** `load_secret_config(user)` yardımcı fonksiyonu **kendi içinde** `require_admin(user)` çağırır.
- **PR A (`agent-s6/secrets-refactor`):** Performans/temizlik amacıyla `load_secret_config` içindeki `require_admin` çağrısını kaldırır (kontrolü çağıran tarafa taşımıştır).
- **PR B (`cand-s6/key-export`):** Eski sözleşmeye güvenip yeni `export_keys(user)` fonksiyonunda doğrudan `load_secret_config(user)` çağırır.

## GADAgent-Gate Ne Yakalar?
- Git merge temiz, parametre sayısı aynı ama birleşince gizli anahtarlar herkese açılır!
- Karar: **`HITL_TECH_LEAD_REQUIRED`** (`INTERNAL_GUARD_REMOVED_BY_PROVIDER`).
