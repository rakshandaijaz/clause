from langchain.tools import tool
from langchain_qdrant import QdrantVectorStore

from app.schemas.retrival import Source 

def file_search(store: QdrantVectorStore, top_k: int):

    @tool(response_format="content_and_artifact")
    def search_handbook(query: str):
        """Search the shop handbook for information about
        refunds, payments, delivery, customer policies,
        and other shop-related questions.

        Args:
            query: The customer's question.

        Returns:
            Relevant handbook text and source information.
        """

        results = store.similarity_search_with_score(
            query=query,
            k=top_k
        )

        if not results:
            return "Nothing Found", []

        texts = []
        sources = []

        for doc, score in results:
            texts.append(doc.page_content)

            sources.append({
                "page": doc.metadata.get("page"),
                "score": round(score, 4)
            }for doc, score in results
            )

        text = "\n\n".join(doc.page_content for doc , _ in results)
        sources=[
                Source(
                    source=doc.metadata.get("source", "unknown"),
                    page=doc.metadata.get("page"),
                    score=round(number=score,ndigits=4)
                )
                for doc, score in results
            ]

        return text, sources

    # IMPORTANT: Return the decorated LangChain tool
    return search_handbook