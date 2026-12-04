# 📦 Barkod Okuyucu

Barkodu okutunca ürünün **rafını, adedini ve satış fiyatını** gösteren uygulama.
Veri Akınsoft'tan alınan Excel dosyasından gelir.

- **Telefona kur (APK):** https://github.com/BlackTurkonline/raf-bulucu/releases/latest → `RafBulucu.apk`
- **Veri dosyası:** `web/data.json` (Excel yüklenince otomatik oluşur, elle değiştirmeyin)

---

## 🔄 Veriyi güncelleme (her seferinde sadece bu)

1. Akınsoft'tan stok-konum listesini **Excel (.xlsx)** olarak alın. Düzenlemeye gerek yok.
2. Bu sayfada **`veri`** klasörüne girin.
3. Sağ üstte **Add file → Upload files** deyin.
4. Excel dosyasını sürükleyip bırakın. Aynı adda dosya varsa üzerine yazılır.
5. Aşağıdaki yeşil **Commit changes** düğmesine basın.

Yaklaşık **2–5 dakika** içinde veri yayınlanır. Telefonlarda uygulama açıldığında yeni veri kendiliğinden gelir. Hemen almak için: **⚙️ Veri / Ayarlar → 🔄 Veriyi güncelle**.

İlerlemeyi **Actions** sekmesinden görebilirsiniz. Yeşil ✓ işareti işin bittiğini gösterir.

> Klasörde birden fazla Excel varsa **en son yüklenen** kullanılır. Eskileri silebilirsiniz.

---

## Nasıl çalışır

| Dosya | Görevi |
|---|---|
| `veri/*.xlsx` | Akınsoft'tan alınan liste (siz yüklersiniz) |
| `scripts/convert.py` | Excel'i `data.json`'a çevirir; barkod, konum, kalan miktar, stok kodu, fiyat ve ürün adı sütunlarını kendisi bulur |
| `web/` | Uygulamanın kendisi (APK'nın içine girer) |
| `.github/workflows/yayinla.yml` | Her Excel yüklemesinde veriyi `web/data.json` olarak kaydeder |
| `.github/workflows/apk.yml` | `web/` değişince yeni APK üretip Releases'e koyar |

Veri güncellemesi için APK'yı yeniden kurmak **gerekmez**.
