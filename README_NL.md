# Some things about RAG (Retrieval Augmented Generation)

Essentiële termen uit het LLM(Large language Model): 
Text computation, Vector, Vectorization, Word/Token Embedding, Sentence Embedding.

**Twee methoden voor "Text computation"**

![Two methods for text computation](/assets/images/text_computation.jpg "Text computation")

**RAG**

![RAG process](/assets/images/rag_process.jpg "RAG")


**A Workflow of RAG**

![Woekflow](/assets/images/workflow.jpg "RAG")


## Kernconcepten in de ontwikkeling van AI agent


**Wet 1: AI moet worden gedwongen om gestructureerde data (JSON) te genereren.**

1. response_format: Bepaal het uitvoerformaat. response_format={"type":"json_object"}
2. JSONSchema: Gebruik een JSON om het gewenste JSON-formaat te beschrijven. [json-schema.org](https://json-schema.org/)


**Function Calling**

Meer over [Function Calling](https://developers.openai.com/api/docs/guides/function-calling)


**Agent Paradigm**

Bij de ontwikkeling van AI-agenten, wanneer we zeggen dat we een paradigma hebben overgenomen (zoals ReAct), betekent dit dat we de volgende drie punten in onze code en prompts hebben gespecifiseerd:

1. Process: Specifieke stappen.
2. Keywords: "How to thought", "How to act".
3. Constraints: Wat is verboden.


Paradigms:

CoT (Chain of Thought), ReAct, Plan-and-Solve, Reflexion en ToT (Tree of Thoughts)


ReAct:

DeepSeak, GPT-4 en Claude 3.5 integreren ReAct: genoemd "Native Function Calling".

Voorbeeld: [example_reAct.py](/examplecode/example_reAct.py)


**Cleaning of Data Cleaning**

Data sources: Beschikbare formaten zijn onder andere DOCX, PDF, tekst, Markdown, CSV, Excel, HTML, afbeeldingen, enz.


"Intelligent document parsing" maakt het werk efficiënter met deep learning. Het integreer modellen om volgende cruciale capaciteiten te hebben:

1. Detectie van documentelementen (kopjes, hoofdtekst,  
afbeelding, tabellen, voettekst, enz.).

2. Correcte structuur op baisi van visuele locatie en semantische logica.

4. Begrijp de relatie van alle elementen (kopjes, subkopjes, hoofdtekst).

5. Semantische associatie over pagina's heen: Identificeer de relaties tussen tabellen en opeenvolgende alinea's op verschillende pagina's. 

Cruciale technologieën

- Pagina-indeling detecteren: Objectdetectie, beschikbare modellen zoals YOLO.

- Element classificeren: Image classification, beschikbare modellen zoals ResNet.

- Structuur begrijpen: Transformer, beschikbare modellen zoals LayoutLM.

- OCR: beschikbare modellen zoals PaddleOCR.


Open Resource Framework: LayoutParser, DocFormer en PP-Structure.

De cruciale resultaten van "Cleaning": de uitvoerformaten zijn JSON of Markdown.  

**Chunk**

Een handige website om "chunk size" en "chunk overlap" te bepalen: [www.chunkviz.com](https://www.chunkviz.com/)

Eleke segement heeft twee fields: data en metadata. Metadata omvat bijvoorbeeld: pagina, auteur, datum, type van kop (bijvoorbeeld: H1, H2...), link, enz.

Voorbeeld code: [splitting.py](/examplecode/splitting.py)

Resultaat
![Resultaat](/assets/images/chunk.jpg)

**Embedding model**

Keuze van "embedding model"

MTEB(Massive Text Embedding Benchmark) is het gezaghebbende evaluatiesysteem dat door Hugging Face wordt gehandhaafd.

Modellen moeten worden getest op een dataset uit het werkelijke gebruik.

Een process

![Embedding](/assets/images/embedding_selection.jpg "Embedding")

**Vector Database**

Index structure: HNSW, IVF, enz.

Beschikbare producties: pgvector, Pinecone, Qdrant, Weaviate, Milvus, Chroma, enz.

Chroma is een handige keuze voor technologie demonstraties (prototype) en applicaties die kleinschalige met kleinschalige data.


**Indexing Algorithm**

Traditionele databases: B-Tree Indexing, Hash Indexing, enz.

Vector databases: Hierarchical Navigable Small World (HNSW) (graphs), Inverted File (IVF) (clustering), Locality-Sensitive Hashing, Product Quantization (PQ), enz.


<table style="border: 2px solid black; border-collapse: collapse;">
  <tr>
    <th style="border: 1px solid black;">Gebruiksscenario's</th>
    <th style="border: 1px solid black;">Aanbevolen indexeringstechnieken</th>
    <th style="border: 1px solid black;">Redenen</th>
  </tr>
  <tr>
    <td style="border: 1px solid black;">High precision requirement</td>
    <td style="border: 1px solid black;">HNSW</td>
    <td style="border: 1px solid black;">Beste prestatie</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Grootschalige data</td>
    <td style="border: 1px solid black;">IVF</td>
    <td style="border: 1px solid black;">Nauwkeurigheid + prestatie</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Beperkt geheugen</td>
    <td style="border: 1px solid black;">PQ</td>
    <td style="border: 1px solid black;">Vectorcompressie</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">High-dimensional sparse vector</td>
    <td style="border: 1px solid black;">LSH</td>
    <td style="border: 1px solid black;">Betere prestatie voor "High-dimensional sparse vector"</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Gemengde scène</td>
    <td style="border: 1px solid black;">HNSW-PQ</td>
    <td style="border: 1px solid black;">Prestatie (HNSW) + compressie (PQ)</td>    
  </tr>
</table>

Geoptimaliseerde indexering (Optimized indexing)

Het proces

![Indexering](/assets/images/optimized_indexing_proces.jpg "Indexering")


**Retrieval algorithm and strategy**

Sparse Retrieval

Dense Retrieval

Sparse Retrieval vs Dense Retrieval


<table style="border: 2px solid black; border-collapse: collapse;">
  <tr>
    <th style="border: 1px solid black;">Vergelijkingsdimensies</th>
    <th style="border: 1px solid black;">Dense Retrieval</th>
    <th style="border: 1px solid black;">Sparse Retrieval</th>
  </tr>
  <tr>
    <td style="border: 1px solid black;">Technology</td>
    <td style="border: 1px solid black;">Het vastleggen van semantische informatie (op basis van vector-embedding)</td>
    <td style="border: 1px solid black;">Gebaseerd op het matchen van trefwoorden</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Manier</td>
    <td style="border: 1px solid black;">Low-dimensional dense vector</td>
    <td style="border: 1px solid black;">High-dimensional dense vector</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Semantisch verstand</td>
    <td style="border: 1px solid black;">Synoniemen en context</td>
    <td style="border: 1px solid black;">Alleen overeenkomende trefwoorden</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Complexiteit</td>
    <td style="border: 1px solid black;">"Vector similarity computing"</td>
    <td style="border: 1px solid black;">"Term frequency" en "Weight"</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Beschikbare scenario's</td>
    <td style="border: 1px solid black;">"Semantic retrieval" + "cross-language retrieval"</td>
    <td style="border: 1px solid black;">"Precise keyword matching"</td>    
  </tr>
  
</table>


**Retrieval algorithm and strategy - Hybrid Retrievak**

Het proces

![Hybrid Retrieval](/assets/images/mixed_retrieval.jpg "Hybrid Retrieval")

Reciprocal Rank Fusion

RRF(d) = Σ(r ∈ R) 1 / (k + r(d))

- d is a document
- R is the set of rankers (retrievers)
- k is a constant (typically 60)
- r(d) is the rank of document d in ranker r

Pseudocode: [example_hybridRetrieval.py](/examplecode/example_hybridRetrieval.py) 


Mogelijke configuratielijst

<table style="border: 2px solid black; border-collapse: collapse;">
  <tr>
    <th style="border: 1px solid black;">Compoment</th>
    <th style="border: 1px solid black;">Aanbevolen configuratie</th>
    <th style="border: 1px solid black;">Uitleg</th>
  </tr>
  <tr>
    <td style="border: 1px solid black;">Chunk size</td>
    <td style="border: 1px solid black;">512 tokens</td>
    <td style="border: 1px solid black;">Chunk overlap: 10% - 15%</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Sparse Retrieval Model</td>
    <td style="border: 1px solid black;">BM25</td>
    <td style="border: 1px solid black;">Het matchen van trefwoorden is de ultieme garantie </td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Dense Retrieval Model</td>
    <td style="border: 1px solid black;">BGE-M3</td>
    <td style="border: 1px solid black;"></td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Weight</td>
    <td style="border: 1px solid black;">Vector 0.7 + Keyword 0.3</td>
    <td style="border: 1px solid black;">Initiële instellingen. Aanpassen aan de hand van de gebruikersscenario's.</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Rerank</td>
    <td style="border: 1px solid black;">BGE-Reranker</td>
    <td style="border: 1px solid black;">De cruciale rol voor het verbeteren van de prestaties.</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Retourneren</td>
    <td style="border: 1px solid black;">RETRIVAL Top 50 -> rerank Top 5 (of 3)</td>
    <td style="border: 1px solid black;">Geselecteerde context</td>    
  </tr>
</table>

### Een van de RAG-architecturen

Hieronder is een voorbeeld van een RAG-systeem dat in een productieomgeving kan worden gebruikt.

![RAG architecture](/assets/images/rag_architecture.jpg "RAG architecture")

Architectuur met dubbele opslag: gebruikmakend van het CQRS-patroon.

<table style="border: 2px solid black; border-collapse: collapse;">
  <tr>
    <th style="border: 1px solid black;">Rol</th>
    <th style="border: 1px solid black;">Opslag</th>
    <th style="border: 1px solid black;">Taken</th>
  </tr>
  <tr>
    <td style="border: 1px solid black;">Command Side</td>
    <td style="border: 1px solid black;">SQL database (PostgreSQL, enz.)</td>
    <td style="border: 1px solid black;">Schrijven, transactie, audit, geaggregeerde statistieken, enz.</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Query Side</td>
    <td style="border: 1px solid black;">Vector database</td>
    <td style="border: 1px solid black;">Vector storage + Semantic retrieval</td>    
  </tr>
</table>


**Checklist voor RAG Architectuur ontwerpbeslissingen**

<table style="border: 2px solid black; border-collapse: collapse;">
  <tr>
    <th style="border: 1px solid black;">Beslissing</th>
    <th style="border: 1px solid black;">Aanbevolen oplossing</th>
  </tr>
  <tr>
    <td style="border: 1px solid black;">Opslag</td>
    <td style="border: 1px solid black;">SQL database + vector database</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Vector database</td>
    <td style="border: 1px solid black;">pgvector (< 5 miljoen vectoren), Milvus/Qdrant (> 5 miljoen vectoren)</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Indexing</td>
    <td style="border: 1px solid black;">HNSW (M=16, ef=64~128)</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Afstandsmetriek</td>
    <td style="border: 1px solid black;">Cosine</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Chunking</td>
    <td style="border: 1px solid black;">"Recursive character text split", 512 tokens + 15% overlap</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Retrieval</td>
    <td style="border: 1px solid black;">Hybrid retrieval (sparse retrieval + dense retrieval) + RRF (Reciprocal Rank Fusion) + Rerank</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Embedding model</td>
    <td style="border: 1px solid black;">BDE-M3, text-embedding-3-large</td>    
  </tr>
</table>




### Het AI Agent-framework is in wezen een evolutie van "slimme chatbots" naar "betrouwbare autonome angenten".

### Memory is key to AI-Agent development
Geheugen is een van de belangrijkste stappen in de evolutie van AI-agenten, van chatbots tot AI-agenten die continu kunnen leren, personaliseren en plannen maken voor de lange termijn.


**Bestaande oplossingen:**
Mem0, Letta, LangMem en Zep.

AI-agenten kunnen met behulp van verschillende technologieën worden gebouwd. Deze uitleg gebruikt LangChain + LangGraph als voorbeeld.

### LangChain & LangGraph

**Oude versie van LangChain**

![LangChain pipeline](/assets/images/langChain_pipeline.jpg "LangChain pipeline")


**LangGraph**

![LangGraph](/assets/images/langGraph.jpg "LangGraph")

Het aantal herhalingen (n) waarin "status != success" is, moet worden beperkt, bijvoorbeeld tot maximaal 5 keer. Anders blijft het proces in een oneindige lus hangen.

**LangGraph structuur**

- Node: Een fuctie (LLM Node -> om LLM op te roepen, Tool Node -> om tools uit te voeren, Processor/logic Node -> utils, enz.)

- Edge: Normal Edge en Conditional Edge.

- State: Gedeelde staat (emoties, herinneringen, mate van intimiteit, enz.)

- Checkpionter: Automatische persistentie (in het geheugen/databases, bijvoorbeeld: SQLite), ondersteuning voor crashherstel en time travel debugging.

- Interrupt: Human-in-the-loop (Gebruikers kunnen binnen het proces correcties, goedkeuringen of terugdraaiingen uitvoeren.)

Checkpointer beheert de "Snapshot" van een cruciale node. De staat van de node wordt opgeslagen in het geheugen of in een database.

Het gebruikt "ThreadID" om elke chat te identificeren en behoudt de context.

Checkpointer is een cruciale functie om geheugen van AI-agenten te persisteren. Daarmee beschikt de AI-agent over de volgende mogelijkheden:
1. Geheugen voor dialogen met meerdere beurten.
2. Vermogen tot herstel na een ineenstoring. Na het herstarten wordt de bewerking vanaf het breekpunt uitgevoerd met "Snapshot" en "ThreadID".
3. Terugkeren: Als er een probleem optreedt in de uitvoer van stap n, waardoor er een eenzienlijke afwijking ontstaat in de uitvoer van stap n+1, is dat geen probleem. Het proces kan naar stap n direct terugkeren en opnieuw uitvoeren. Stap n+1 kan direct worden uitgevoerd.

LangGraph gebruikt "Store" om cruciale informatie tussen sessies op te slaan.

Beschikbare opslagoplossingen:
1. SQLite -> SqliteSaver
2. PostgresSQL -> PostgresSaver of PostgresStore
3. Redis -> RedisSaver


HITL: Human-in-the-loop

Essentiële taken moeten door human worden goedgekeurd voordat ze kunnen worden uitgevoerd. 

![Human-in-the-loop](/assets/images/HITL.jpg "Human-in-the-loop")

Pseudocode: [hitl.py](/examplecode/hitl.py)



(...)


