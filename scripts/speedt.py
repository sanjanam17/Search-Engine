import time
import math
from statistics import mean

from search_engine.dataset import load_corpus, load_queries
from search_engine.connect import SearchEngine


documents = load_corpus("datasets/scifact/corpus.jsonl")
queries = load_queries("datasets/scifact/queries.jsonl")

# Measure how long it takes to build the search engine
start = time.perf_counter()

engine = SearchEngine(documents)

build_time = time.perf_counter() - start


# Get all queries
query_list = list(queries.values())

# Warm up the engine
for query in query_list[:10]:
    engine.search(query, top_k=10)


# Measure search speed
query_times = []

start_total = time.perf_counter()

for query in query_list:
    start = time.perf_counter()

    engine.search(query, top_k=10)

    elapsed = time.perf_counter() - start
    query_times.append(elapsed)

total_time = time.perf_counter() - start_total


# Calculate performance measurements
average_time = mean(query_times) * 1000

sorted_times = sorted(query_times)
p95_index = math.ceil(0.95 * len(sorted_times)) - 1
p95_time = sorted_times[p95_index] * 1000

queries_per_second = len(query_list) / total_time


print("\n--- Search Engine Speed Results ---")
print(f"Documents indexed: {len(documents)}")
print(f"Queries tested: {len(query_list)}")

print(f"\nIndex build time: {build_time:.4f} seconds")
print(f"Average search time: {average_time:.4f} ms")
print(f"P95 search time: {p95_time:.4f} ms")
print(f"Queries per second: {queries_per_second:.2f}")