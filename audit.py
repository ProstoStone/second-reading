import torch,json
import numpy as np
from sentence_transformers import SentenceTransformer
torch.set_num_threads(3)
data={}
for i in range(14): data.update(json.load(open(f'result{i}.json')))
model=SentenceTransformer("sentence-transformers/LaBSE")
def encode(items):
 return model.encode(list(items),batch_size=24,normalize_embeddings=True,show_progress_bar=True)
a=encode(data)
b=encode(data.values())
scores=(a*b).sum(1)
json.dump(scores.tolist(),open('scores.json','w'))
