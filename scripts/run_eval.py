from statistics import mean

from search_engine.dataset import load_corpus, load_queries, load_qrels
from search_engine.connect import SearchEngine
from search_engine.eval import calculate_recall, calc_rankquality


documents = load_corpus("datasets/scifact/corpus.jsonl")
queries = load_queries("datasets/scifact/queries.jsonl")
qrels = load_qrels("datasets/scifact/qrels/test.tsv")

engine = SearchEngine(documents)

recall_scores = []
ranking_scores = []

for query_id, relevance in qrels.items():
    if query_id not in queries:
        continue

    results = engine.search(queries[query_id], top_k=10)
    ranked_ids = [doc_id for doc_id, score in results]

    relevant_ids = {
        doc_id for doc_id, score in relevance.items()
        if score > 0
    }

    recall_scores.append(calculate_recall(ranked_ids, relevant_ids))
    ranking_scores.append(calc_rankquality(ranked_ids, relevance))


print(f"Documents indexed: {len(documents)}")
print(f"Queries evaluated: {len(recall_scores)}")
print(f"Mean Recall@10: {mean(recall_scores):.4f}")
print(f"Mean nDCG@10: {mean(ranking_scores):.4f}")