from .index import InvertedIndex
from .ranking import BM25
class SearchEngine:
    def __init__(self, docs:dict[int,str]):
        self.docs=docs
        self.index=InvertedIndex()
        self.index.build(docs)
        self.ranker=BM25(self.index)

    def search(self, query:str,top_k:int=5)->list[tuple[int,float]]:
        if top_k<=0:
            return []
        opt=self.index.get_doc(query)
        res=[]
        for d_id in opt:
            score=self.ranker.score(query,d_id)
            res.append((d_id, score))
        res.sort(key=lambda x:(-x[1], x[0]))
        return res[:top_k]
