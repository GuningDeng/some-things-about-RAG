import nltk
nltk.download('punkt')
from nltk.tokenize import word_tokenize

from rank_bm25 import BM250kapi # pip install rank-bm25
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class HybridSearcher:
    """
    Hybrid seacher: Achieving efficient retrieval using Sparse Retrieval and Dense Retrieval.
    """

    def __init__(self, documents, sparse_weight=0.5, dense_weight=0.5):
        """
        Initial

        Args:
        documents: Text list
        sparse_weight
        dense_weight
        """

        self.documents = documents
        self.sparse_weight = sparse_weight
        self.dense_weight = dense_weight

        # Initial Sparse Searcher
        tokenized_docs = [list(word_tokenize(doc) for doc in documents)]
        self.bm25 = BM250kapi(tokenized_docs)

        # Intitial Dense Searcher
        self.dense_embedding = self._build_dense_embedding(documents)


    def _build_dense_embedding(self, documents):
        """
        Build dense vector embedding
        
        Args: 
        documents: Text list

        """

        # only example, using here random vectors
        # in practice, real vector embedding models are used.
        np.random.seed(42)
        return np.random.rand(len(documents), 128)
    
    def _get_query_embedding(self, query):
        """
        get vector embedding of query

        Args:
        query: query string

        """

        # only example, using here random vectors
        # in practice, real vector embedding models are used.
        np.random.seed(hash(query) % 1000)
        return np.random.rand(128)
    

    def search(self, query, top_k=5):
        """
        execute hybrid retrieval

        Args:
        query: query string
        top_k: number of results returned

        Returns:
        result of hybrid retrieval
        """

        # Sparse retrieval
        tokenized_query = list(word_tokenize(query))
        sparse_scores = self.bm25.get_scores(tokenized_query)

        # Dense retrieval
        query_embedding = self._get_query_embedding(query)
        dense_similarities = cosine_similarity(
            query_embedding.reshape(1, -1),
            self.dense_embeddings
        )[0]

        # Standardized scores
        sparse_scores_normalized = (sparse_scores - sparse_scores.min()) / (sparse_scores.max() - sparse_scores.min() + 1e-8)
        dense_scores_normalized = (dense_similarities -dense_similarities.min()) / (dense_similarities.max() - dense_similarities.min() + 1e-8)

        # Weight
        hybrid_scores = (self.sparse_weight * sparse_scores_normalized + self.dense_weight * dense_scores_normalized)

        # return top top_k results
        sorted_indices = np.argsort(hybrid_scores)[::-1][:top_k]

        results = []
        for idx in sorted_indices:
            results.append({
                "document": self.documents[idx],
                "score": hybrid_scores[idx],
                "sparse_scores": sparse_scores[idx],
                "dense_score": dense_similarities[idx]
            })
        
        return results
    

# usage
if __name__=="__main__":
    documents = [
        "Machine learning is a branch of Artific Interlegant",
        "Deep learning is a type of machine learning",
        "AI and machine learning are developing rapidly",
        "Natural language processing is a core technology of AI",
        "Computer vision is an important application of AI"
    ]

    searcher = HybridSearcher(documents, sparse_weight=0.6, dense_weight=0.4)
    results = searcher.search("AI", top_k=3)

    print("Hybrid retrieval: ")
    for i, result in enumerate(results, start=1):
        print(f"{i}.{result['document']}")
        print(f"  score: {result['score']:.4f}")
        print(f"  Spare score: {result['sparse_scores']:.4f}")
        print(f"  Spare score: {result['dense_scores']:.4f}")
