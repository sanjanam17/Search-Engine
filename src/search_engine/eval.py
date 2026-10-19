import math
def calculate_recall(ranked_ids:list[int], relevant:set[int], k:int=10)->float:
    if not relevant:
        return 0.0
    pulled=set(ranked_ids[:k])
    acc=pulled.intersection(relevant)
    return len(acc)/len(relevant)

def calc_score(scores):
    tot=0.0
    for pos, score in enumerate(scores):
        tot+=(2**score-1)/math.log2(pos+2)
    return tot

def calc_rankquality(searchRes, relevanceScore, k=10):
    scores=[relevanceScore.get(doc_id, 0) for doc_id in searchRes[:k]]
    wanted=sorted(relevanceScore.values(), reverse=True)[:k]
    bestScore=calc_score(wanted)
    if bestScore==0:
        return 0.0
    accScore=calc_score(scores)
    return accScore/bestScore
