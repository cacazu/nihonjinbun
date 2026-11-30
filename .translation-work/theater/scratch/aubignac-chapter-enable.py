from pathlib import Path
p=Path('aubignac-append.py'); s=p.read_text(encoding='utf-8-sig')
s=s.replace("count=int(count)","count=int(count)\nchapter=sys.argv[4] if len(sys.argv)>4 else 'book1-ch1'")
s=s.replace("section_id='book1-ch1'","section_id=chapter")
s=s.replace("d['segments'].extend(bat)","if chapter not in {s['id'] for s in d['sections']}:\n assert bat[0]['kind']=='heading'\n d['sections'].append(dict(id=chapter,parent_id='book1',kind='chapter',heading_segment_ids=[bat[0]['id']],origin='source'))\nd['segments'].extend(bat)")
p.write_text(s,encoding='utf-8')
