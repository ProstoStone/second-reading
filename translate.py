import re,html
from pathlib import Path
from lxml import html as h
src=Path('.')
ru=re.compile('[а-яА-ЯёЁ]')
def process(s,fn):
 def trans(m):
  t=m[0]; a=t.strip()
  if not ru.search(a):return t
  return t.replace(a,fn(a))
 def token(m):
  q=m[0]
  if q.startswith(('<script','<style')):
   return re.sub(r'[А-Яа-яЁё][^\x00-\x1f"\x27`<>$]*',trans,q)
  if q.startswith('<'):
   return re.sub(r'(?<=")[^"]*[а-яА-ЯЁё][^"]*(?=")',trans,q) if ru.search(q) else q
  return trans(m)
 return re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<[^>]+>|[^<]+',token,s,flags=re.S)
titles=[h.document_fromstring((src/f'{i:02}.html').read_text()).xpath('//h1')[0].text_content() for i in range(1,51)]
import ctranslate2,json
from transformers import MarianTokenizer
tok=MarianTokenizer.from_pretrained('Helsinki-NLP/opus-mt-ru-en')
model=ctranslate2.Translator('model',device='cpu',compute_type='int8',intra_threads=3)
strings={}
for p in sorted(src.glob('*.html')):
 def collect(s):
  strings.setdefault(s, re.split(r'(?<=[.!?])\s+(?=[А-ЯЁ«])',html.unescape(s)))
  return s
 process(p.read_text(),collect)
queue=sorted({x for line in strings.values() for x in line},key=len)
done={}
for i in range(0,len(queue),64):
 batch=queue[i:i+64]
 tokens=[tok.convert_ids_to_tokens(tok.encode(x)) for x in batch]
 assert max(map(len,tokens))<510
 for x,pred in zip(batch,model.translate_batch(tokens,beam_size=3,max_decoding_length=510)):
  done[x]=tok.decode(tok.convert_tokens_to_ids(pred.hypotheses[0]),skip_special_tokens=True)
 print(i,len(queue),flush=True)
Path('english.json').write_text(json.dumps({s:' '.join(done[x] for x in parts) for s,parts in strings.items()},ensure_ascii=False))
