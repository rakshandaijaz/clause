import json
from app.services.chat import RAGService

rag = RAGService()

with open("evals/golden.jsonl", encoding="utf-8") as f:
    tests = [json.loads(line) for line in f if line.strip()]

try:
    for test in tests:
        if test["type"] != "answerable":
            continue

        print("\n" + "=" * 80)
        print("ID:", test["id"])
        print("QUESTION:", test["question"])
        print("EXPECTED:", test["must_include"])

        results = rag.store.similarity_search_with_score(
            query=test["question"],
            k=10
        )

        if not results:
            print("NO CHUNKS RETRIEVED")
            continue

        for i, (doc, score) in enumerate(results, 1):
            print(f"\nCHUNK {i} | SCORE: {score:.4f}")
            print("SOURCE:", doc.metadata.get("source"))
            print("PAGE:", doc.metadata.get("page"))
            print("CONTENT:", doc.page_content[:1000])

finally:
    rag.close()
