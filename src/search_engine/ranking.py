from .index import InvertedIndex
from .tokenizer import tokenize
import math

class BM25:
    def __init__(self, index:InvertedIndex):
        self.index=index
        self.k1=1.5
        self.b=0.75
        self.N=len(self.index.dlength)
        if self.N>0:
            self.avgdl=sum(self.index.dlength.values())/self.N
        else:
            self.avgdl=0.0

    def idf(self, term: str) -> float:
        df = len(self.index.postings.get(term, {}))
        return math.log(1 + (self.N - df + 0.5) / (df + 0.5))

    def score(self, query: str, d_id: int) -> float:
        if d_id not in self.index.dlength or self.avgdl == 0:
            return 0.0
        score = 0.0
        tokens = set(tokenize(query))
        doc_length = self.index.dlength[d_id]
        for t in tokens:
            postings = self.index.postings.get(t, {})
            tf = postings.get(d_id, 0)
            if tf == 0:
                continue
            t_idf = self.idf(t)
            numerator = tf * (self.k1 + 1)
            denominator = tf + self.k1 * (1 - self.b + self.b * (doc_length / self.avgdl))
            score += t_idf * (numerator / denominator)
        return score
