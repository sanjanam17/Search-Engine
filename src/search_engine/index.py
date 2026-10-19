from .tokenizer import tokenize
from collections import Counter
class InvertedIndex:
    def __init__(self):
        self.postings={}
        self.dlength={}
    def build(self, documents:dict[int,str])->None:
        self.postings={}
        self.dlength={}
        for d_id, text in documents.items():
            tokens=tokenize(text)
            self.dlength[d_id]=len(tokens)
            freq=Counter(tokens)
            for w, c in freq.items():
                if w not in self.postings:
                    self.postings[w]={}
                self.postings[w][d_id]=c
    def get_doc(self, query:str)->set[int]:
        docs=set()
        tokens=tokenize(query)
        for w in tokens:
            postings=self.postings.get(w, {})
            docs.update(postings.keys())
        return docs
    

