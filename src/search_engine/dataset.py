import json
from pathlib import Path
import csv


def load_corpus(path: str) -> dict[int, str]:
    documents = {}

    with Path(path).open("r", encoding="utf-8") as file:
        for line in file:
            record = json.loads(line)
            d_id = int(record["_id"])
            title = record.get("title", "")
            abstract = record.get("text", "")

            documents[d_id] = f"{title} {abstract}".strip()

    return documents


def load_queries(path: str) -> dict[str, str]:
    queries = {}

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            record = json.loads(line)
            queries[str(record["_id"])] = record["text"]

    return queries


def load_qrels(path: str) -> dict[str, dict[int, int]]:
    qrels = {}

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            query_id = str(row["query-id"])
            document_id = int(row["corpus-id"])
            relevance = int(row["score"])

            if query_id not in qrels:
                qrels[query_id] = {}

            qrels[query_id][document_id] = relevance

    return qrels