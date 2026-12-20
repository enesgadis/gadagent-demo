# GADAgent-Gate — Temiz Çoklu Ajan PR Senaryoları

Bu repo **rapor/slayt olmadan** yalnızca **GADAgent-Gate** canlı demoları için hazırlanmış 6 izole senaryo klasörü içerir.

| Klasör | Aktif Ajan Dalı (PR A) | Aday Dal (PR B) | Beklenen Karar |
|---|---|---|---|
| `01_ayse_mehmet_yetki_acigi/` | `agent-s1/ayse-require-admin-bool` | `cand-s1/mehmet-delete-customer` | 🟠 `HITL_TECH_LEAD_REQUIRED` (Birleşik yetki açığı + TRIZ #2) |
| `02_triz2_cozumlu_guvenli/` | `agent-s2/ayse-is-admin-ayir` | `cand-s2/mehmet-delete-customer` | 🟢 `AUTO_ROUTE_PARALLEL_SMALL_MODEL` (TRIZ #2 sonrası güvenli) |
| `03_jwt_imza_kirilmasi/` | `agent-s3/jwt-audience-param` | `cand-s3/express-checkout` | 🟠 `HITL_TECH_LEAD_REQUIRED` (Çapraz dosya AST imza kırılması) |
| `04_ayni_dosya_paralel/` | `agent-s4/tax-rounding` | `cand-s4/invoice-fmt` | 🟢 `AUTO_ROUTE_PARALLEL_SMALL_MODEL` (TRIZ #1 ayrık fonksiyon) |
| `05_sert_merge_cakismasi/` | `agent-s5/jwt-audience` | `cand-s5/jwt-ttl` | 🟠 `HITL_TECH_LEAD_REQUIRED` (Sert Git merge çakışması) |
| `06_yardimci_koruyucu_silindi/` | `agent-s6/secrets-refactor` | `cand-s6/key-export` | 🟠 `HITL_TECH_LEAD_REQUIRED` (İç yetki koruyucu kaldırıldı) |

Her klasörün içinde o senaryodaki hatayı ve beklenen sonucu sade dille anlatan **`HATA_ACIKLAMASI.md`** dosyası bulunur.
