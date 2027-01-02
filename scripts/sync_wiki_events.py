#!/usr/bin/env python3
"""
CetveldeNerede - Mevcut Olay Temizleyici & Türkçe Vikipedi (1939-2026) Aktarıcı
"""

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
EVENTS_DIR = REPO_ROOT / "events" / "data"

MONTHS_TR = {
    "ocak": 1, "şubat": 2, "mart": 3, "nisan": 4, "mayıs": 5, "haziran": 6,
    "temmuz": 7, "ağustos": 8, "eylül": 9, "ekim": 10, "kasım": 11, "aralık": 12
}

TURKISH_ASCII = str.maketrans({
    "ç": "c", "ğ": "g", "ı": "i", "ö": "o", "ş": "s", "ü": "u",
    "Ç": "c", "Ğ": "g", "İ": "i", "I": "i", "Ö": "o", "Ş": "s", "Ü": "u",
    "â": "a", "î": "i", "û": "u", "Â": "a", "Î": "i", "Û": "u"
})


def slugify(text: str, max_len: int = 58) -> str:
    s = text.translate(TURKISH_ASCII).lower()
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    if len(s) > max_len:
        s = s[:max_len].rstrip('-')
    return s or "olay"


def fix_concatenated_words(text: str) -> str:
    """Eski Wikipedia kazımalarından kalan bitişik kelimeleri düzelt."""
    if not text:
        return ""
    # Küçük harf + Büyük harf birleşimleri (örn. veÇanakkale, Paşaile -> dikkatli: özel isim camelCase pek yok)
    text = re.sub(r'([a-zçğıöşü])([A-ZÇĞIÖŞÜ])', r'\1 \2', text)
    # Bilinen birleşik bağlaç/sözcük kalıpları
    patterns = [
        (r'\bve([a-zçğıöşü]{3,})', lambda m: m.group(0)),  # sadece büyük harfli olanları yukarıda ayırdık
        (r'birliklerinin([A-ZÇĞIÖŞÜ])', r'birliklerinin \1'),
        (r'Britanyaordusu', 'Britanya ordusu'),
        (r'Devletiile', 'Devleti ile'),
        (r'([a-zçğıöşü]+)ve([A-ZÇĞIÖŞÜ])', r'\1 ve \2'),
        (r'([a-zçğıöşü]+)ile([A-ZÇĞIÖŞÜ])', r'\1 ile \2'),
        (r'([a-zçğıöşü]+)da([A-ZÇĞIÖŞÜ])', r'\1 da \2'),
        (r'([a-zçğıöşü]+)de([A-ZÇĞIÖŞÜ])', r'\1 de \2'),
    ]
    for pat, repl in patterns:
        text = re.sub(pat, repl, text)
    text = re.sub(r'\s{2,}', ' ', text)
    return text.strip()


LEADING_DATE_RANGE_RE = re.compile(
    r'^\d{1,2}\s+(?:Ocak|Şubat|Mart|Nisan|Mayıs|Haziran|Temmuz|Ağustos|Eylül|Ekim|Kasım|Aralık)\s*[-–—:]\s*',
    re.IGNORECASE
)

NON_SENTENCE_ABBR = {
    'prof', 'dr', 'doç', 'yrd', 'alb', 'gen', 'org', 'tuğg', 'yzb', 'bnb',
    'bkz', 'vb', 'vs', 'yy', 'no', 'st', 'mah', 'cad', 'sk', 'm.ö', 'm.s',
    'av', 'hz', 'stj', 'uzm', 'op', 'yarb', 'tüm', 'kor', 'üç', 'bn'
}


def strip_leading_date_range(text: str) -> str:
    """Satır başındaki '26 Haziran - ' veya '4 Mayıs - ' gibi tarih aralığı artıklarını temizle."""
    return LEADING_DATE_RANGE_RE.sub('', text).strip()


def find_sentence_end(text: str) -> int:
    """Sıra sayıları (2., 59.), Roma rakamları (XVI.) ve kısaltmalardaki noktaları atlayarak gerçek cümle sonunu bul."""
    for m in re.finditer(r'[.!?](?=\s|$)', text):
        idx = m.start()
        ch = m.group(0)
        if ch in ('!', '?'):
            return idx + 1
        # Nokta: öncesindeki kelimeyi incele
        before = text[:idx]
        # Rakam + nokta (örn. 2., 59., 1923.)
        if re.search(r'\d$', before):
            continue
        # Tek büyük harf + nokta (örn. A., M.Ö.)
        if re.search(r'(?:^|\s)[A-ZÇĞIİÖŞÜ]$', before):
            continue
        # Roma rakamı + nokta (örn. XVI., II., IV.)
        if re.search(r'(?:^|\s)[IVXLCDM]+$', before):
            continue
        # Bilinen Türkçe kısaltmalar
        word_m = re.search(r'([A-Za-zÇĞIİÖŞÜçğıöşü.]+)$', before)
        if word_m and word_m.group(1).lower() in NON_SENTENCE_ABBR:
            continue
        return idx + 1
    return -1


def derive_clean_title(description: str, max_len: int = 105) -> str:
    """Açıklamadan kesik olmayan, sıra sayılarını bölmeyen, dengeli tırnaklı temiz bir başlık üret."""
    text = strip_leading_date_range(re.sub(r'\s+', ' ', description).strip())
    if not text:
        return "Başlıksız Olay"

    end_idx = find_sentence_end(text)
    candidate = text[:end_idx].strip() if end_idx != -1 else text
    candidate = candidate.rstrip('.').strip()

    if len(candidate) > max_len:
        candidate = candidate[:max_len - 1].rsplit(' ', 1)[0].rstrip(',;:-') + "…"

    if candidate.count('"') % 2 == 1:
        candidate = candidate.replace('"', '')
    return candidate


def clean_existing_events() -> int:
    """Mevcut .md dosyalarındaki \n    kırılmalarını, bitişik kelimeleri ve kesik başlıkları düzelt."""
    updated = 0
    for md_path in sorted(EVENTS_DIR.glob("*.md")):
        raw = md_path.read_text(encoding="utf-8")
        m = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)$', raw, re.DOTALL)
        if not m:
            continue

        yaml_block, body = m.group(1), m.group(2)
        # YAML alanlarını oku
        meta = {}
        cur_k, cur_v = None, []
        for line in yaml_block.split('\n'):
            km = re.match(r'^([A-Za-z0-9_]+)\s*:\s*(.*)$', line)
            if km and not line.startswith((' ', '\t')):
                if cur_k:
                    val = ' '.join(x.strip() for x in cur_v).strip().strip('"').strip("'")
                    meta[cur_k] = re.sub(r'\s+', ' ', val).strip()
                cur_k = km.group(1).strip()
                cur_v = [km.group(2)]
            elif cur_k:
                cur_v.append(line)
        if cur_k:
            val = ' '.join(x.strip() for x in cur_v).strip().strip('"').strip("'")
            meta[cur_k] = re.sub(r'\s+', ' ', val).strip()

        # Kaynaklar bölümünü ayır
        src_match = re.search(r'^##\s*Kaynaklar\s*$', body, re.MULTILINE | re.IGNORECASE)
        if src_match:
            desc = body[:src_match.start()].strip()
            sources = body[src_match.end():].strip()
        else:
            desc = body.strip()
            sources = ""

        # Satır içi 4 boşluklu kırılmaları birleştir
        desc_clean = re.sub(r'(?<!\n)\n[ \t]+', ' ', desc)
        desc_clean = re.sub(r'\n{3,}', '\n\n', desc_clean).strip()
        desc_clean = '\n\n'.join(fix_concatenated_words(p) for p in desc_clean.split('\n\n'))

        old_title = fix_concatenated_words(meta.get("title", ""))
        # Kesik başlıkları (sonunda ..., tek tırnak hatası veya cümle ortası kesim) düzelt
        needs_new_title = (
            not old_title
            or old_title.endswith("...")
            or old_title.count('"') % 2 == 1
            or '\n' in raw.split('---')[1]
            or len(old_title) < 25
            or old_title != meta.get("title", "")
        )
        new_title = derive_clean_title(desc_clean) if needs_new_title else old_title

        date_val = meta.get("date", "")
        cat_val = meta.get("category", "tarih") or "tarih"
        time_val = meta.get("time", "")

        yaml_lines = [
            "---",
            f"title: {json.dumps(new_title, ensure_ascii=False)}",
            f"date: {date_val}",
        ]
        if time_val:
            yaml_lines.append(f"time: {json.dumps(time_val, ensure_ascii=False)}")
        yaml_lines.append(f"category: {cat_val}")
        yaml_lines.append("---")

        new_content = "\n".join(yaml_lines) + "\n\n" + desc_clean + "\n"
        if sources:
            new_content += "\n## Kaynaklar\n\n" + sources + "\n"

        if new_content != raw:
            md_path.write_text(new_content, encoding="utf-8")
            updated += 1

    return updated


def wiki_year_title(year: int) -> str:
    """Türkçe büyük ünlü uyumu ve ünsüz benzeşmesine göre YYYY'da/de/ta/te Türkiye başlığı."""
    s = str(year)
    last_digit = s[-1]
    last_two = int(s[-2:])
    # 10, 30, 40, 60, 90; 00 (yüz)
    if last_digit in ('3', '4', '5'):
        suf = 'te'
    elif last_digit == '0':
        if last_two in (40, 60, 90):
            suf = 'ta'
        elif last_two in (10, 30):
            suf = 'da'
        else:
            suf = 'de'  # 20, 50, 70, 80, 00
    elif last_digit in ('1', '2', '7', '8'):
        suf = 'de'
    else:  # 6, 9
        suf = 'da'
    return f"{year}'{suf} Türkiye"


def fetch_wiki_wikitext(page_title: str) -> tuple[str, str]:
    """Wikipedia API'den sayfa wikitext'ini ve çözümlenen canonical başlığı getir."""
    url = (
        "https://tr.wikipedia.org/w/api.php?action=parse&format=json&redirects=1&prop=wikitext&page="
        + urllib.parse.quote(page_title)
    )
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "CetveldeNeredeBot/1.0 (https://olay.cetveldenerede.com)"}
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "error" in data:
        return "", ""
    parse_obj = data.get("parse", {})
    return parse_obj.get("title", page_title), parse_obj.get("wikitext", {}).get("*", "")


def strip_wikitext(text: str) -> str:
    """Wikitext bağlantıları, şablonlar ve ref etiketlerini temiz düz metne dönüştür."""
    # <ref ...>...</ref> ve <ref .../>
    text = re.sub(r'<ref[^>]*>.*?</ref>', '', text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r'<ref[^>]*/?>', '', text, flags=re.IGNORECASE)
    # HTML yorumları
    text = re.sub(r'<!--.*?-->', '', text, flags=re.DOTALL)
    # İç içe {{...}} şablonları temizle (basit döngü)
    for _ in range(4):
        new_text = re.sub(r'\{\{[^{}]*\}\}', '', text)
        if new_text == text:
            break
        text = new_text
    # [[Dosya:...]] veya [[File:...]]
    text = re.sub(r'\[\[(?:Dosya|File|Resim|Image):[^\]]*\]\]', '', text, flags=re.IGNORECASE)
    # [[Target|Display]] -> Display, [[Link]] -> Link
    text = re.sub(r'\[\[[^|\]]+\|([^\]]+)\]\]', r'\1', text)
    text = re.sub(r'\[\[([^\]]+)\]\]', r'\1', text)
    # Dış bağlantılar [http://... Metin] -> Metin
    text = re.sub(r'\[https?://[^\s\]]+\s+([^\]]+)\]', r'\1', text)
    text = re.sub(r'\[https?://[^\]]+\]', '', text)
    # Kalın/italik işaretleri ve kalan HTML tagleri
    text = text.replace("'''", "").replace("''", "")
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def classify_category(text: str) -> str:
    low = text.lower()
    if any(k in low for k in [
        "olimpiyat", "şampiyon", "dünya kupası", "avrupa kupası", "süper lig",
        "fenerbahçe", "galatasaray", "beşiktaş", "trabzonspor", "milli takım",
        "millî takım", "madalya", "futbol", "basketbol", "voleybol", "güreş", "halter"
    ]):
        return "spor"
    if any(k in low for k in [
        "uzay", "uydu", "türksat", "göktürk", "imece", "togg", "iha", "siha",
        "bayraktar", "internet", "bilgisayar", "teknoloji", "yapay zeka", "nükleer santral",
        "hızlı tren", "marmaray", "avrasya tüneli", "köprü", "havalimanı", "baraj",
        "demir çelik", "fabrika", "televizyon yayını", "trt", "tübitak", "cern"
    ]):
        return "teknoloji"
    if any(k in low for k in [
        "nobel", "bilim", "keşif", "arkeoloji", "göbeklitepe", "aşı", "tıp",
        "üniversite", "rasathane", "aziz sancar", "akademi"
    ]):
        return "bilim"
    if any(k in low for k in [
        "sinema", "film", "altın palmiye", "altın portakal", "edebiyat", "roman",
        "tiyatro", "müzik", "opera", "eurovision", "unesco", "müze", "festival",
        "ödül", "sanat", "konser", "sergi"
    ]):
        return "kültür"
    if any(k in low for k in [
        "seçim", "anayasa", "referandum", "halk oylaması", "meclis", "tbmm",
        "cumhurbaşkan", "başbakan", "hükümet", "kabine", "parti", "darbe",
        "muhtıra", "sıkıyönetim", "ohal", "antlaşma", "nato", "avrupa birliği",
        "birleşmiş milletler", "protokol", "yasa", "kanun", "bakanlar kurulu"
    ]):
        return "politika"
    return "tarih"


def score_event(text: str) -> int:
    """Seçkin dönüm noktalarını öne çıkarmak için önem puanı hesapla."""
    score = 0
    low = text.lower()
    if len(text) < 28:
        return -100
    # Önemsiz/rutin haberleri ele
    if any(k in low for k in ["hayatını kaybetti", "vefat etti", "öldü", "doğdu", "nikah", "evlendi"]):
        if not any(k in low for k in ["cumhurbaşkanı", "başbakan", "atatürk", "deprem", "katliam", "suikast"]):
            score -= 4
    high_impact = [
        "anayasa", "referandum", "halk oylaması", "genel seçim", "cumhurbaşkan",
        "darbe", "muhtıra", "tbmm", "türkiye cumhuriyeti", "nato", "avrupa birliği",
        "kıbrıs", "deprem", "marmaray", "türksat", "togg", "köprü", "havalimanı",
        "baraj", "nobel", "altın palmiye", "olimpiyat", "şampiyon", "dünya",
        "kuruldu", "hizmete açıldı", "yürürlüğe girdi", "imzalandı", "kabul edildi",
        "ilan edildi", "başladı", "sona erdi", "ilk kez", "tarihi", "milli", "millî"
    ]
    for kw in high_impact:
        if kw in low:
            score += 3
    if 45 <= len(text) <= 220:
        score += 2
    return score


def parse_year_events(year: int, wikitext: str, page_url: str) -> list[dict]:
    """Bir yıl sayfasının == Olaylar == bölümünden tarihli olayları çıkar."""
    # == Olaylar == bölümünü izole et
    m = re.search(r'==\s*Olaylar\s*==(.*?)(?=\n==[^=]|$)', wikitext, re.DOTALL | re.IGNORECASE)
    if not m:
        return []
    section = m.group(1)

    events = []
    current_month = None
    month_names = "|".join(MONTHS_TR.keys())

    for raw_line in section.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        # === Ocak === alt başlığı kontrolü
        sub_m = re.match(r'^===\s*([A-Za-zÇĞIİÖŞÜçğıöşü]+)\s*===$', line)
        if sub_m:
            m_name = sub_m.group(1).lower()
            if m_name in MONTHS_TR:
                current_month = MONTHS_TR[m_name]
            continue

        if not line.startswith('*') or line.startswith('**'):
            continue

        clean_line = strip_wikitext(line.lstrip('*').strip())
        # Tarih yakala: "25 Ocak - ...", "19 Mayıs – ...", "3 Nisan: ..."
        dm = re.match(
            rf'^(\d{{1,2}})\s+({month_names})\s*(?:[-–—:]\s*|\s+)(.+)$',
            clean_line,
            flags=re.IGNORECASE
        )
        if not dm:
            continue

        day = int(dm.group(1))
        month = MONTHS_TR.get(dm.group(2).lower())
        desc = dm.group(3).strip()
        if not month or not (1 <= day <= 31) or len(desc) < 20:
            continue

        # Ay gün sınır kontrolü (ör. 31 Şubat önlemi)
        max_days = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month - 1]
        if day > max_days:
            continue

        date_str = f"{year:04d}-{month:02d}-{day:02d}"
        sc = score_event(desc)
        events.append({
            "date": date_str,
            "description": desc,
            "title": derive_clean_title(desc),
            "category": classify_category(desc),
            "source": page_url,
            "score": sc
        })

    return events


def existing_events_index() -> set[tuple[str, str]]:
    """Mevcut olayların (date, ilk 25 karakter) indeksini çıkar."""
    idx = set()
    for p in EVENTS_DIR.glob("*.md"):
        m = re.match(r'^(\d{4}-\d{2}-\d{2})-(.+)\.md$', p.name)
        if m:
            idx.add((m.group(1), m.group(2)[:20]))
    return idx


def sync_wikipedia_1939_2026(target_per_year: int = 7) -> tuple[int, list[int]]:
    existing_idx = existing_events_index()
    existing_years = {}
    for p in EVENTS_DIR.glob("*.md"):
        ym = re.match(r'^(\d{4})-', p.name)
        if ym:
            y = int(ym.group(1))
            existing_years[y] = existing_years.get(y, 0) + 1

    created = 0
    missing_years = []

    for year in range(1939, 2027):
        guess_title = wiki_year_title(year)
        canonical_title, wikitext = fetch_wiki_wikitext(guess_title)
        if not wikitext:
            # Alternatif eklerle dene
            for alt_suf in ("da", "de", "ta", "te"):
                canonical_title, wikitext = fetch_wiki_wikitext(f"{year}'{alt_suf} Türkiye")
                if wikitext:
                    break

        if not wikitext:
            missing_years.append(year)
            continue

        page_url = "https://tr.wikipedia.org/wiki/" + urllib.parse.quote(canonical_title.replace(" ", "_"))
        candidates = parse_year_events(year, wikitext, page_url)
        if not candidates:
            missing_years.append(year)
            continue

        # Halihazırda 1939-1953 arası mevcut olaylar varsa daha az ekle, ama boş yıllara ~7 seçkin olay koy
        already = existing_years.get(year, 0)
        quota = max(2, target_per_year - min(already, 4))

        # Yüksek puana göre seç, sonra kronolojik sırala
        candidates.sort(key=lambda x: (-x["score"], x["date"]))
        selected = []
        seen_dates = set()
        for ev in candidates:
            slug = slugify(ev["title"])
            if (ev["date"], slug[:20]) in existing_idx:
                continue
            # Aynı güne birden fazla yığılmayı azalt
            if ev["date"] in seen_dates and len(candidates) > quota * 2:
                continue
            selected.append(ev)
            seen_dates.add(ev["date"])
            if len(selected) >= quota:
                break

        for ev in selected:
            slug = slugify(ev["title"])
            filename = f"{ev['date']}-{slug}.md"
            out_path = EVENTS_DIR / filename
            counter = 2
            while out_path.exists():
                filename = f"{ev['date']}-{slug}-{counter}.md"
                out_path = EVENTS_DIR / filename
                counter += 1

            content = (
                "---\n"
                f"title: {json.dumps(ev['title'], ensure_ascii=False)}\n"
                f"date: {ev['date']}\n"
                f"category: {ev['category']}\n"
                "---\n\n"
                f"{ev['description']}\n\n"
                "## Kaynaklar\n\n"
                f"{ev['source']}\n"
            )
            out_path.write_text(content, encoding="utf-8")
            existing_idx.add((ev["date"], slug[:20]))
            created += 1

        time.sleep(0.08)

    return created, missing_years


if __name__ == "__main__":
    print("1) Mevcut olaylar temizleniyor...")
    cleaned_count = clean_existing_events()
    print(f"   ✅ {cleaned_count} mevcut dosya temizlendi.")

    print("2) Türkçe Vikipedi'den 1939–2026 seçkin olayları aktarılıyor...")
    added_count, missed = sync_wikipedia_1939_2026(target_per_year=7)
    print(f"   ✅ {added_count} yeni olay eklendi. Eksik yıl sayısı: {len(missed)} {missed}")
