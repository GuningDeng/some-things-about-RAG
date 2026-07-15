# ==================== RAG Memory Aggregator ====================
class MemoryInRAGCompressor:
    def __init__(self, llm, collection):
        self.llm = llm
        self.collection = collection  # Object of Chroma Collection, or object of other vector database
        self.compress_chain = prompt_template | self.llm
        self.embed_model = "your_embed_model" # Ollama model

    def get_embedding(self, text: str):
        """Call ollama to get vector"""
        response = ollama.embeddings(model=self.embed_model, prompt=text)
        return response["embedding"]

    def run_consolidation(self, target_category: str):
        print(f"\n🌙 [Regular tasks] Scanning fragments in ChromaDB '{target_category}'...")

        # 1. Use Chroma API to filter Metadata
        collection_data = self.collection.get(
            where={"category": target_category}
        )
        
        ids = collection_data["ids"]
        documents = collection_data["documents"]

        if len(ids) <= 1:
            print("  -> There are fewer than 2 fragments, so aggregation is not necessary.")
            return

        print(f"  -> Foun {len(ids)} fragments, Preparing to start aggregation...")
        
        # 2. Join fragments
        fragments_text = "\n".join([f"fragment {i+1}: {doc}" for i, doc in enumerate(documents)])

        print("\n【LangChain LLM is performing logical aggregation...】")
        # 3. Call LLM for logical reorganization
        result = self.compress_chain.invoke({"fragments": fragments_text})
        consolidated_fact = result.content
        print(f"✅ Aggregation results: \n{consolidated_fact}")

        # 4. 【Physical Operations】：Deleting old fragments using the native API
        print(f"\n🗑️ Physically deleting {len(ids)} old fragments(vector)...")
        self.collection.delete(ids=ids)

        # 5. Generate new vector and insert
        new_id = str(uuid.uuid4())
        print(f"💾 Call Ollama to generate new vectors and insert they into ChromaDB...")
        new_embedding = self.get_embedding(consolidated_fact)
        
        self.collection.add(
            ids=[new_id],
            documents=[consolidated_fact],
            embeddings=[new_embedding],
            metadatas=[{"category": target_category, "consolidated": True}]
        )
        print("🌙 [Timed task completed] Memory cleaning complete! \n")