# Senaryo 04 — Aynı Dosya, Farklı Fonksiyon (TRIZ #1 Paralel)

## Bu Klasör Ne Gösterir?
- **PR A (`agent-s4/tax-rounding`):** `calculator.py` içindeki `calculate_tax` fonksiyonunu günceller.
- **PR B (`cand-s4/invoice-fmt`):** Aynı `calculator.py` dosyasındaki **tamamen farklı** `format_invoice_line` fonksiyonunu günceller.

## Beklenen Kapı Sonucu
- Klasik dosya kilidi gereksiz yere bekletirdi.
- GADAgent-Gate: AST ile fonksiyonların ayrık olduğunu ve Git `merge-tree`'nin temiz olduğunu doğrular → **TRIZ #1 Bölümleme** ile kilidi açar ve **`AUTO_ROUTE_PARALLEL_SMALL_MODEL`** (Yeşil) verir.
