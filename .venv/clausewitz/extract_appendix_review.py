"""Extract source-only review material from the immutable TextGrid TEI snapshot."""
from pathlib import Path
import collections
import hashlib
import json
import re
import unicodedata
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent
XML = BASE / 'volume3.xml'
NS = '{http://www.tei-c.org/ns/1.0}'
root = ET.parse(XML).getroot()
body = root.find(f'{NS}text/{NS}body')
annex = [e for e in body if e.tag == NS + 'div'][-1]
paths, pages, ends, parents = {}, {}, {}, {}
current = {'printed_page': None, 'facs': None}


def tag(e):
    return e.tag.removeprefix(NS)


def inventory(e, path):
    if tag(e) == 'pb':
        current.update(printed_page=e.get('n'), facs=e.get('facs'))
    paths[e] = path
    pages[e] = current.copy()
    counts = collections.Counter()
    for child in e:
        parents[child] = e
        counts[tag(child)] += 1
        inventory(child, f'{path}/tei:{tag(child)}[{counts[tag(child)]}]')
    ends[e] = current.copy()


inventory(root, '/tei:TEI')
SEMANTIC = {'head', 'p', 'item', 'trailer', 'note', 'cell'}
KINDS = {'head': 'heading', 'p': 'paragraph', 'item': 'list_item',
         'trailer': 'paragraph', 'note': 'note_body', 'cell': 'table_cell'}


def text_of(e, top=True, corrected=False):
    """Keep a unit's own text; nested list units and notes are separate records."""
    t = tag(e)
    if t in {'fw', 'pb', 'figure', 'table'}:
        return ''
    if not top and t in SEMANTIC:
        return ''
    if t == 'lb':
        return '\n'
    if t == 'choice':
        selected = e.find(NS + ('corr' if corrected else 'sic'))
        return text_of(selected, corrected=corrected) if selected is not None else ''
    s = e.text or ''
    for child in e:
        s += text_of(child, top=False, corrected=corrected)
        s += child.tail or ''
    return s


def normalize(text):
    text = text.replace('ſ', 's')
    for plain, umlaut in [('a', 'ä'), ('o', 'ö'), ('u', 'ü'),
                          ('A', 'Ä'), ('O', 'Ö'), ('U', 'Ü')]:
        text = text.replace(plain + '\u0364', umlaut)
    # Join only a letter-hyphen-newline-lowercase continuation. Keep other hyphens.
    text = re.sub(r'([^\W\d_])-\s*\n\s*(?=[^\W\d_A-Z])', r'\1', text)
    return unicodedata.normalize('NFC', re.sub(r'\s+', ' ', text).strip())


sections, section_for, units, unit_for, figures = [], {}, [], {}, []
divs = [e for e in annex.iter() if tag(e) == 'div']
for i, div in enumerate(divs, 1):
    sid = f'appendix-section-{i:03d}'
    parent = parents.get(div)
    while parent is not None and parent not in section_for:
        parent = parents.get(parent)
    section_for[div] = sid
    headings = [normalize(text_of(c)) for c in div if tag(c) == 'head']
    sections.append({'id': sid, 'parent_id': section_for.get(parent),
                     'heading_source': headings, 'xpath': paths[div],
                     'start': pages[div], 'end': ends[div]})


def enclosing_section(e):
    while e not in section_for:
        e = parents[e]
    return section_for[e]


for element in annex.iter():
    t = tag(element)
    if t not in SEMANTIC:
        continue
    raw = text_of(element)
    normalized = normalize(raw)
    if not normalized:
        continue
    uid = f'appendix-unit-{len(units) + 1:04d}'
    unit_for[element] = uid
    parent = parents.get(element)
    while parent is not None and parent not in unit_for:
        parent = parents.get(parent)
    unit = {'id': uid, 'kind': KINDS[t], 'section_id': enclosing_section(element),
            'xpath': paths[element], 'start': pages[element], 'end': ends[element],
            'raw_text': raw, 'source_text': normalized}
    if parent is not None:
        unit['parent_unit_id'] = unit_for[parent]
    corrections = []
    for choice in element.iter(NS + 'choice'):
        owner = parents.get(choice)
        while owner is not None and tag(owner) not in SEMANTIC:
            owner = parents.get(owner)
        if owner is not element:
            continue
        sic, corr = choice.find(NS + 'sic'), choice.find(NS + 'corr')
        corrections.append({'original': normalize(text_of(sic)),
                            'digital_correction': normalize(text_of(corr)),
                            'xpath': paths[choice]})
    if corrections:
        unit['digital_corrections_not_silently_adopted'] = corrections
    if t == 'note':
        unit.update(label=element.get('n'), place=element.get('place'))
    units.append(unit)

for element in annex.iter():
    if tag(element) not in {'figure', 'table'}:
        continue
    parent = parents.get(element)
    while parent is not None and parent not in unit_for:
        parent = parents.get(parent)
    figures.append({'id': f'appendix-figure-{len(figures) + 1:02d}',
                    'tei_element': tag(element), 'xpath': paths[element],
                    'location': pages[element],
                    'parent_unit_id': unit_for.get(parent),
                    'section_id': enclosing_section(element),
                    'note_ja': ('TEIでは空table。初版266頁画像でa,b,cの三段配置図と確認。'
                                if tag(element) == 'table' else
                                'TEIは図の位置のみ。図中文字は初版画像で別途確認する。')})

image_ids = {'220': '20499345', '228': '20499353', '232': '20499357',
             '266': '20499391', '267': '20499392', '268': '20499393'}
images = []
for page, image_id in image_ids.items():
    path = BASE / f'appendix-page-{page}.jpg'
    if not path.exists():
        continue
    from PIL import Image
    with Image.open(path) as im:
        width, height = im.size
    images.append({'printed_page': page, 'file': path.name,
                   'url': f'https://www.e-rara.ch/download/webcache/1000/{image_id}',
                   'width': width, 'height': height,
                   'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                   'rights': 'Public Domain Mark 1.0',
                   'evidence_url': 'https://www.e-rara.ch/zut/content/titleinfo/20498226',
                   'attribution': 'ETH-Bibliothek Zürich, Rar 33843: 1-3, '
                                  'https://doi.org/10.3931/e-rara-73563'})

out = {'source_url': 'https://textgridlab.org/1.0/tgcrud-public/rest/textgrid%3A4bjm9.0/data',
       'source_landing_url': 'https://textgridrep.org/browse/4bjm9.0',
       'source_file': XML.name, 'source_sha256': hashlib.sha256(XML.read_bytes()).hexdigest(),
       'edition': 'Vom Kriege, Dritter Theil, Berlin: Ferdinand Dümmler, 1834 (first edition)',
       'coverage': 'Appendices, printed pages 203–386, including appendix title headings.',
       'rights_note_ja': 'TEI内部はCC0・gemeinfrei、TextGrid掲載画面はCC-BY-4.0。'
                         '利用時は両表示を区別して記録。画像は別個体のe-rara初版(PDM)。',
       'normalization_ja': ['原XMLをそのまま保存しSHA-256を記録。XML要素のXPathと原刊頁・facsを保持。',
                            'head/p/item/trailer/noteを単位化。入れ子itemと注本文は親本文から除いて別単位とする。',
                            'fwの丁付・折記号と空の図/tableを本文文字列から除く。図/table位置はfiguresに別記。',
                            'choiceはsicを原文としcorrは別記。suppliedは電子翻刻の補字を保持する。',
                            'raw_textは長いs・合成ウムラウト・行末分綴を保持。source_textはſ→s、'
                            'a/o/uとU+0364→ä/ö/ü、文字間の行末hyphen+改行を接合、空白連続を半角1個、NFC。',
                            '図中文字はTEIに収録されていない。図/page画像を参照して別途転記。翻訳文は含まない。'],
       'page_inventory': [pages[annex]] + [pages[e] for e in annex.iter(NS + 'pb')],
       'sections': sections, 'units': units, 'figures': figures, 'images': images}
target = BASE / 'appendix-source.json'
target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'file': str(target), 'sections': len(sections), 'units': len(units),
                  'kinds': dict(collections.Counter(u['kind'] for u in units)),
                  'figures': len(figures), 'images': len(images),
                  'sha256': out['source_sha256']}, ensure_ascii=False))
