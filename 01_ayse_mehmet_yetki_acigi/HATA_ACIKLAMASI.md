# Senaryo 01 — Ayşe / Mehmet Birleşik Yetki Açığı (Ana Final Vakası)

## Bu Klasördeki Problem Nedir?
- **Başlangıç (`main`):** `require_admin(user)` yönetici olmayan kullanıcıda `ForbiddenError` **hata fırlatır**.
- **PR A (`agent-s1/ayse-require-admin-bool`):** Ayşe'nin ajanı kodu sadeleştirip `require_admin` fonksiyonunu hata fırlatmak yerine `True/False` döndürecek hale getirir ve mevcut `orders.py` çağrısını günceller. Testi **GEÇER**.
- **PR B (`cand-s1/mehmet-delete-customer`):** Mehmet'in ajanı aynı gün eski sözleşmeye güvenip `customers.py` içinde dönüş değerini kontrol etmeden `require_admin(user)` çağırır. Testi **GEÇER**.

## Neden Klasik Araçlar Kaçırır?
- **Git `merge-tree`:** Farklı dosyalar → **0 çakışma**
- **Klasik AST (parametre kontrolü):** Fonksiyon adı ve parametre sayısı (`1`) aynı → **0 uyarı**

## GADAgent-Gate Ne Yakalar?
- Karar: **`HITL_TECH_LEAD_REQUIRED`** (`RAISE_TO_RETURN_UNCHECKED_CALL`)
- Konum: `01_ayse_mehmet_yetki_acigi/app/customers.py:6`
- **TRIZ #2 Ayırma Çözümü:** `require_admin` hata fırlatmaya devam etsin; `True/False` dönen yeni fonksiyon **`is_admin`** olsun.
