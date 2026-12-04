"""veri/ klasöründeki en yeni Akınsoft Excel dosyasını web/data.json'a çevirir.
GitHub Actions her yüklemede bunu otomatik çalıştırır. Elle:  python scripts/convert.py
"""
import glob, json, os, re, sys, datetime
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "web", "data.json")

GUESS = {  # uygulamadaki sütun tahminiyle aynı
    "barcode": ["barkod", "barcode", "ean"],
    "location": ["raf", "konum", "lokasyon", "reyon", "adres", "location"],
    "qty": ["kalan", "mevcut", "bakiye", "miktar", "adet", "qty"],
    "code": ["stokkodu", "ürünkodu", "kod"],
    "price": ["satışfiyat", "satisfiyat", "fiyatıkdvli", "fiyatikdvli", "fiyat"],
    "name": ["stokadı", "stokadi", "ürünadı", "urunadi", "malzemeadı", "açıklama", "aciklama", "ad"],
}


def key(s):
    return re.sub(r"\s+", "", str(s or "").strip().replace("I", "ı").replace("İ", "i").lower())


def clean(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    s = str(v).strip()
    m = re.fullmatch(r'="(.*)"', s)  # Akınsoft ="0012" biçimi
    return (m.group(1) if m else s).strip()


def main():
    def uploaded_at(p):  # GitHub'da dosya tarihi yok sayılır; son commit zamanını kullan
        import subprocess
        try:
            t = subprocess.run(["git", "log", "-1", "--format=%ct", "--", p], cwd=ROOT,
                               capture_output=True, text=True).stdout.strip()
            return int(t) if t else os.path.getmtime(p)
        except Exception:
            return os.path.getmtime(p)
    files = sorted(glob.glob(os.path.join(ROOT, "veri", "*.xlsx")), key=uploaded_at)
    if not files:
        sys.exit("veri/ klasöründe .xlsx yok")
    src = files[-1]
    ws = openpyxl.load_workbook(src, read_only=True, data_only=True).worksheets[0]
    grid = [[clean(c) for c in r] for r in ws.iter_rows(values_only=True)]

    h = next((i for i, r in enumerate(grid) if any(re.search("barkod|barcode", c, re.I) for c in r)), 0)
    heads = [c or f"Sütun {i+1}" for i, c in enumerate(grid[h])]
    cols, used = {}, set()
    for f, words in GUESS.items():
        for w in words:
            hit = next((x for x in heads if x not in used and w in key(x)), None)
            if hit:
                cols[f] = hit; used.add(hit); break
    if "barcode" not in cols:
        sys.exit(f"Barkod sütunu bulunamadı. Başlıklar: {heads}")

    keep = [(heads.index(c), c) for c in cols.values()]
    rows = []
    for r in grid[h + 1:]:
        if not any(r):
            continue
        rows.append({c: (r[i] if i < len(r) else "") for i, c in keep})

    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3)))
    data = {"rows": rows, "cols": cols, "date": now.strftime("%d.%m.%Y %H:%M"), "source": os.path.basename(src)}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{os.path.basename(src)} -> data.json: {len(rows)} satır, sütunlar: {cols}")


if __name__ == "__main__":
    main()
