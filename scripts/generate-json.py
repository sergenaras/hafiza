#!/usr/bin/env python3
"""
CetveldeNerede - Event JSON Generator
events/data/ klasöründeki tüm .md dosyalarını okur ve events/events.json oluşturur.
"""

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path


NON_SENTENCE_ABBR = {
    'prof', 'dr', 'doç', 'yrd', 'alb', 'gen', 'org', 'tuğg', 'yzb', 'bnb',
    'bkz', 'vb', 'vs', 'yy', 'no', 'st', 'mah', 'cad', 'sk', 'm.ö', 'm.s'
}


def extract_title_from_description(description):
    """Açıklamadan ilk cümleyi başlık olarak çıkar (sıra sayıları ve kısaltmaları bölmeden)."""
    if not description:
        return "Başlıksız Olay"

    text = re.sub(r'\s+', ' ', description).strip()
    end_idx = -1
    for m in re.finditer(r'[.!?](?=\s|$)', text):
        idx = m.start()
        if m.group(0) in ('!', '?'):
            end_idx = idx + 1
            break
        before = text[:idx]
        if re.search(r'\d$', before) or re.search(r'(?:^|\s)[A-ZÇĞIİÖŞÜ]$', before) or re.search(r'(?:^|\s)[IVXLCDM]+$', before):
            continue
        wm = re.search(r'([A-Za-zÇĞIİÖŞÜçğıöşü.]+)$', before)
        if wm and wm.group(1).lower() in NON_SENTENCE_ABBR:
            continue
        end_idx = idx + 1
        break

    title = text[:end_idx].strip() if end_idx != -1 else text
    title = title.rstrip('.').strip()
    if len(title) > 110:
        title = title[:107].rsplit(' ', 1)[0] + "..."
    return title


def clean_text(text):
    """Metni temizle - gizli etiketleri ve gereksiz kırılmaları kaldır."""
    if not text:
        return ""

    text = re.sub(r'<!--.*?-->', '', text, flags=re.DOTALL)
    text = re.sub(r'[_*]No response[_*]', '', text)
    # Paragraf içi hard-wrap girintilerini (\n    ) tek boşluğa birleştir
    text = re.sub(r'(?<!\n)\n[ \t]+(?![-*•\d])', ' ', text)
    text = re.sub(r'\n\s*\n+', '\n\n', text)
    return text.strip()


def parse_yaml_frontmatter(yaml_content):
    """Çok satırlı tırnaklı değerleri destekleyen basit YAML front matter ayrıştırıcı."""
    event = {}
    lines = yaml_content.split('\n')
    current_key = None
    current_val_lines = []

    def commit_current():
        if current_key is None:
            return
        raw = ' '.join(part.strip() for part in current_val_lines).strip()
        if (raw.startswith('"') and raw.endswith('"')) or (raw.startswith("'") and raw.endswith("'")):
            raw = raw[1:-1]
        raw = re.sub(r'\s+', ' ', raw).strip()
        if raw and raw.lower() not in ['null', 'none', '_no response_', '*no response*']:
            event[current_key] = raw
        else:
            event[current_key] = ''

    for line in lines:
        key_match = re.match(r'^([A-Za-z0-9_]+)\s*:\s*(.*)$', line)
        if key_match and (current_key is None or not line.startswith((' ', '\t'))):
            commit_current()
            current_key = key_match.group(1).strip()
            current_val_lines = [key_match.group(2)]
        elif current_key is not None:
            current_val_lines.append(line)

    commit_current()
    return event


def parse_markdown_file(file_path):
    """Markdown dosyasını parse et ve event bilgilerini çıkar."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"⚠️  HATA: {file_path.name} dosyası okunamadı: {e}")
        return None

    yaml_pattern = r'^---\s*\n(.*?)\n---\s*\n(.*)$'
    match = re.match(yaml_pattern, content, re.DOTALL)

    if not match:
        print(f"⚠️  Uyarı: {file_path.name} dosyasında YAML front matter bulunamadı")
        return None

    yaml_content = match.group(1)
    body_content = match.group(2).strip()
    event = parse_yaml_frontmatter(yaml_content)
    body_content = clean_text(body_content)

    sources_pattern = r'^##\s*Kaynaklar\s*$'
    sources_match = re.search(sources_pattern, body_content, re.MULTILINE | re.IGNORECASE)

    if sources_match:
        description = body_content[:sources_match.start()].strip()
        sources = body_content[sources_match.end():].strip()
        event['description'] = clean_text(description)
        event['sources'] = clean_text(sources)
    else:
        event['description'] = body_content
        event['sources'] = ''

    if not event.get('title') and event.get('description'):
        event['title'] = extract_title_from_description(event['description'])

    if event.get('category') == 'diğer' and event.get('other_category'):
        event['category'] = event.get('other_category').strip()

    event.pop('other_category', None)
    event['filename'] = file_path.name

    if not event.get('title') or not event.get('date'):
        print(f"⚠️  Uyarı: {file_path.name} dosyasında zorunlu alan eksik")
        return None

    try:
        event_date_str = event.get('date', '').strip()
        event_time_str = event.get('time', '').strip()
        event['original_time'] = event_time_str if event_time_str else ""

        time_pattern = re.compile(r'^([01]\d|2[0-3]):([0-5]\d)$')
        if event_time_str and time_pattern.match(event_time_str):
            full_iso_str = f"{event_date_str}T{event_time_str}:00"
        else:
            full_iso_str = f"{event_date_str}T12:00:00"

        event_date = datetime.fromisoformat(full_iso_str)
        event['date'] = full_iso_str
        event['year'] = event_date.year
        event.pop('time', None)
    except ValueError as e:
        print(f"⚠️  HATA: {file_path.name} - Geçersiz tarih formatı: {e}")
        return None

    return event


def generate_events_json():
    """Ana fonksiyon - events.json dosyasını oluştur."""
    script_dir = Path(__file__).parent
    repo_root = script_dir.parent
    events_dir = repo_root / 'events' / 'data'
    output_file = repo_root / 'events' / 'events.json'

    print(f"📂 Events klasörü: {events_dir}")
    print(f"📄 Çıktı dosyası: {output_file}")
    print("-" * 50)

    if not events_dir.exists():
        print(f"❌ HATA: Events klasörü bulunamadı: {events_dir}")
        return False

    md_files = sorted(list(events_dir.glob('*.md')))
    now_iso = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

    if not md_files:
        output_data = {
            "events": [],
            "metadata": {
                "total_events": 0,
                "generated_at": now_iso,
                "generator": "CetveldeNerede JSON Generator v2.1"
            }
        }
        output_file.parent.mkdir(parents=True, exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, ensure_ascii=False, indent=2)
        return True

    events = []
    success_count = 0
    error_count = 0

    for md_file in md_files:
        event = parse_markdown_file(md_file)
        if event:
            events.append(event)
            success_count += 1
        else:
            error_count += 1

    events.sort(key=lambda x: x['date'], reverse=True)

    output_data = {
        "events": events,
        "metadata": {
            "total_events": len(events),
            "generated_at": now_iso,
            "generator": "CetveldeNerede JSON Generator v2.1",
            "success_count": success_count,
            "error_count": error_count
        }
    }

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"✨ BAŞARILI! {len(events)} olay yazıldı (Hatalı: {error_count})")
    print(f"📊 Dosya boyutu: {output_file.stat().st_size:,} bytes")
    return True


if __name__ == "__main__":
    sys.exit(0 if generate_events_json() else 1)
