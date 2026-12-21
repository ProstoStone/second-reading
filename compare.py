import os,json,re,time,requests,concurrent.futures,html
data={}
for i in range(5):data.update(json.load(open(f'review{i}.json')))
idx=int(os.environ['PART'])
keys=[k for k in data if len(k)>=24 and not re.fullmatch('.*(?:→|↗|Второе чтение|декабря 2026)',k)][idx::14]
url='http://127.0.0.1:8080'
for n in range(100):
 try:
  if requests.get(url+'/health',timeout=3).ok:break
 except requests.RequestException:pass
 time.sleep(1)
def trans(k):
 prompt='<start_of_turn>user\nYou are a professional Russian (ru) to English (en) translator. Your goal is to accurately convey the meaning and nuances of the original Russian text while adhering to English grammar, vocabulary, and cultural sensitivities. Produce only the English translation, without any additional explanations or commentary. Please translate the following Russian text into English:\n\n'+html.unescape(k)+'<end_of_turn>\n<start_of_turn>model\n'
 a=requests.post(url+'/completion',json=dict(prompt=prompt,n_predict=min(460,48+len(k)),temperature=0,repeat_penalty=1.04,cache_prompt=True,stop=['<end_of_turn>']),timeout=420)
 a.raise_for_status()
 return a.json()['content'].strip()
with concurrent.futures.ThreadPoolExecutor(5) as pool:
 d={}
 for k,t in zip(keys,pool.map(trans,keys)):
  d[k]=t
  if len(d)%20==0:print(len(d),len(keys),flush=True)
json.dump(d,open(f'result{idx}.json','w'),ensure_ascii=False)
