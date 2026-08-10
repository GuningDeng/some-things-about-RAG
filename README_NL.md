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

**Cruciale scenario's voor de verwerking van "AI-Agent Memory"**

De verzamelde gedetailleerde informatie wordt geïdentificeerd, gecategoriseerd en gecomprimeerd, en vervolgens opgeslagen zoals het geheugen van de agents. Anders worden opslagruimte en tokens verspild en wordt het geheugen van de AI-agent ook vervuild.

Twee cruciale stappen

- Informatie-extractie
- Geheugencompressie

**Informatie-extractie**

Het doel van informatie-extractie:
Impliciete gebruikerskenmerken kunnen worden afgeleid uit de onuitgesproken betekenis van de dialoog.

In de stap gebruiken wij LLM om informatie te extraheren en om de resultaten in JSON-formaat uit te voeren.
Om de geëxtraheerde informatie uit te voeren kunnen de volgende vier methoden gebruikt worden:
1. List of facts
2. List of facts with tags
3. Event Stream and Scenario Summary
4. Relational Triples

De resultaten van de informatie-extractie zijn afhankelijk van het gebruikte LLM-model. 

Het volgende dialoogfragment dient als voorbeeld:

- User: Ik denk erover om vanavond een drankje te doen, heb u nog aanbevelingen?
- Assistant: Oké meneer, de koffiebar hiernaast heeft een aanbieding, u kunt het proberen.
- User: Meent u dat serieus? Ze hebben geen Jupiler, dus ik zal het met cola moeten doen.

Pseudocode van "List of facts": [fact_list.py](/examplecode/fact_list.py)

Door het "gemini-3-flash-preview"-model te gebruiken om deze dialoog te verwerken, verkregen we het volgende resultaat:

![List of facts](/assets/images/fact_list.jpg "List of facts")

Onze verwacht: 
- Gebruiker wil vanavond een drankje.
- Gebruiker drinkt dranken met een laag alcoholgehalte of een normaal alcoholgehalte en frisdranken.

Andere LLM-modellen kunnen betere performantie hebben. 

De dialoog bevat twee belangrijke stukken informatie: 
1. Doelen op korte termijn: Gebruiker wil vanavond een drankje.
2. Gebruikersvoorkeuren op de lange termijn: Gebruiker drinkt dranken met een laag alcoholgehalte of een normaal alcoholgehalte en frisdranken.

Tijdens de bewerking van LLM kan deze classificatie afgerond worden. We hebben nu de methode "Categorized list of facts" ontgrendeld.

<mark>Moderne RAG-oplossingen maken geen gebruik van eenvoudige vectoropslag. In plaats daarvan slaan ze metadata op in relationele databases en vectoren in vectordatabases.</mark>

Verwachte JSON-datastructuur voor de uitvoer:

```
{
"facts": [
    {
      "content": "The preferred technology stack is Java.",
      "category": "preference" // voorkeur
    },
    {
      "content": "Develop an identity verification management system.",
      "category": "short_term_goal" // doelen op korte termijn
    }
  ]
}
```

Hieronder volgt een opslagstrategie gebaseerd op JSON-datastructuren:
- Tijdelijke doelen kunnen tijdelijk worden opgeslagen.

- Persoonlijke voorkeuren op de lange termijn kunnen worden aangepakt met een duurdere maar duurzamere oplossing zoals RAG.


De voordelen van de strategie: 

1. Voorkomt: I/O-overhead en een explosie van "vervuilde data".

2. Voorkomt: Vervuiling van "Vector retrieval" (RAG Disaster).

3. Voorkomt chaos in statusbeheer:

- Doelen op de korte termijn zijn in wezen "status van taken" in plaats van "facts".

- "Facts" zijn statisch (bijvoorbeeld: een gebruiker drinkt geen sterke dranken.), terwijl doelen dynamisch zijn (bijvoorbeeld: te doen -> bezig -> voltooid). Databases zijn beter in het beheren van feiten dan in het beheren van deze frequente statusovergangen.



Doelen op de korte termijn wordt in het geheugen opgeslagen (Bijvoorbeeld: in State of LangGraph). Het kan in het dialoog blijven voortleven, maar het wordt niet in het langetermijngeheugen opgeslagen.

![Categorized list of facts](/assets/images/fact_list_category.jpg "Categorized list of facts")

```
class AgentState(TypedDict):
    # Berichtenwachtrij van de dialoog:  Kortetermijndoelen worden als "Message" hierheen gestuurd en opgeslagen.
    messages: Annotated[list[BaseMessage], add_messages]
    # Langetermijngeheugen (Facts list) (zoals voorkeuren, technologiestack) worden gesimuleerd voor latere opslag in ChromaDB.
    long_term_facts: Annotated[list[dict], operator.add]
```

![Opslagstrategie](/assets/images/fact_list_category_1.jpg "Opslagstrategie")

Gebruik "Hybrid search" om de efficiëntie en resultaten te verbeteren.

```
results_tech = collection.query(
        query_texts=["I want to write some code to generate random numbers. Please refer to my development environment."],
        n_results=2,
        where={"category": "tech_stack"}
    )
```

**Geheugencompressie**

1. Context Window Message Compression

2. Memory compression in RAG (a "noise reduction mechanism" for long-term memory)

**Context Window Message Compression**

Naarmate gebruiker en assistent dagelijks met elkaar chatten, groeit de gespreksgeschiedenis （History） enorm. Als alle chatlogs telkens in het context(Context Window) van het LLM-model propt, leidt dat tot drie fatale problemen:

- Overschrijding van de tokenlimiet: De maximale contextlengte van het model wordt direct overschreden, wat fouten veroorzaakt.

- Stijgende kosten: De kosten zullen exponentieel stijgen.

- "Inattention": Zelfs de meest geavanceerde LLM-modellen zullen een "Lost in the Middle"-fenomeen ervaren bij extreem lange teksten, waardoor ze de kernpunten niet kunnen onthouden.


Oplossing: Rolling Summary

Over het algemeen worden twee vooraf ingestelde parameters gebruikt:

1. Aantal beveiligingstokens (bijvoorbeeld: 10k Tokens)

2. Aantal tokens dat compressie activeert (bijvoorbeeld: 20k Tokens)

![Rolling Summary](/assets/images/rolling_summary.jpg "Rolling Summary")

De voordelen van deze oplossing zijn:

- Door het continu comprimeren van gegevens uit het verleden wordt de contextlengte verkort.

- Recente chatgegevens worden niet gewist.

Agents zoals Cursor gebruiken deze oplossing.

Voorbeeld:

```
class SummaryBufferMemory:
    def __init__(self, llm, max_tokens=120, safe_tokens=60):
        """
        :param max_tokens: Het veiligheids waterpeil voor het activeren van de compressie (ingesteld op 120 in de demo,  4000-20000 in daadwerkelijke projecten projecten)
        :param safe_tokens: Wanneer compressie is ingeschakeld, moet het aantal Tokens in recente dialoog blijven (60 in de demo, doorgaans 1.000-5.000 in projecten).
        """
        self.llm = llm
        self.max_tokens = max_tokens
        self.safe_tokens = safe_tokens
        
        self.current_summary = ""
        self.messages = []
        
        # Initialize tiktoken
        self.encoder = tiktoken.get_encoding("cl100k_base")
        # Compress chain
        self.compress_chain = prompt_template | self.llm

    def get_token_count(self, text: str) -> int:
        return len(self.encoder.encode(text))

    def add_message(self, message):
        """Voeg een nieuw bericht toe en controleer of compressie moet worden geactiveerd."""
        self.messages.append(message)
        self._check_and_compress()

    def _check_and_compress(self):
        # 1. Bereken het huidige totale aantal Tokens.
        summary_tokens = self.get_token_count(self.current_summary) if self.current_summary else 0
        messages_tokens = sum(self.get_token_count(msg.content) for msg in self.messages)
        total_tokens = summary_tokens + messages_tokens

        # 2. Als de limieten niet zijn overschreden
        if total_tokens <= self.max_tokens:
            return

        messages_to_compress = []

        # 3. De juiste logica: "First in, first out"
        # Bewaar ten minste één bericht.
        while total_tokens > self.max_tokens and len(self.messages) > 1:
            # list.pop(0) 
            oldest_msg = self.messages.pop(0)
            messages_to_compress.append(oldest_msg)
            
            # Totale updates
            total_tokens -= self.get_token_count(oldest_msg.content)

        # 4. Voer samenvoegcompressie uit
        if messages_to_compress:
            history_text = "\n".join([f"{'User' if isinstance(m, HumanMessage) else 'Assistant'}: {m.content}" for m in messages_to_compress])
            
            print(f"  -> {len(messages_to_compress)} old messages is being compressed...")
            result = self.compress_chain.invoke({
                "old_summary": self.current_summary if self.current_summary else "（No）",
                "history_text": history_text
            })
            
            # Update status
            self.current_summary = result.content
            print("  -> ✅ Compression complete！")
```

**Memory compression in RAG (a "noise reduction mechanism" for long-term memory)**

Nadat de geëxtraheerde atomaire feiten (Facts) continu zijn opgeslagen in vectordatabases zoals ChromaDB, hoeft het RAG-systeem zich geen zorgen te maken over tokenoverloop (omdat deze op de harde schijf is opgeslagen). Maar het systeem kampt echter wel met "Retrieval Contamination / RAG Poisoning" en "Semantic Redundancy".

Bijvoorbeeld:

![RAG Memory Compression](/assets/images/rag_compressie.jpg "RAG Memory Compression")


Dit leidt onvermijdelijk tot twee problemen:

1. Dubbele content resulteert in verspilde Tokens

2. Belangrijke informatie die wordt overstemd door ruis

Als de strategie van de agent in het bovenstaande voorbeeld bijvoorbeeld is om alleen de eerste 3 resultaten van de retrieval van RAG op te halen, mist deze het bericht "10 juni: Gebruiker vindt de architectuur van FastAPI eenvoudiger dan die van Java Spring.", wat de keuze voor een bepaalde technologiestack ernstig zou kunnen beïnvloeden.


Kort samengevat:

- Kernprobleem: Te veel vergelijkbare, irrelevante fragmenten in de database zorgen ervoor dat "Similarity Search" naar dubbele content opleveren, zelfs inclusief oude, tegenstrijdige informatie, wat kan hallucinaties veroorzaken bij LLM.

- Datastructuur: vectoren (embeddings) verspreid in een hoogdimensionale ruimte.

De oplossing:  Asynchrone compressie

Periodiek, of wanneer er meer dan bijvoorbeeld 50 feiten in dezelfde categorie zijn, worden alle sterk op elkaar lijkende vectoren in de database opgehaald en aan LLM toegevoegd voor aggregatie.

Vervolgens:

1. De oude gegevens fysiek of logisch verwijderen

2. De geaggregeerde gegevens in de vectordatabase invoegen

Pseudocode van "Memory compression in RAG": [memory_in_rag_compress.py](/examplecode/memory_in_rag_compress.py)


Vergelijking tussen "Context Window Message Compression" en "Memory compression in RAG (a "noise reduction mechanism" for long-term memory)"

<table style="border: 2px solid black; border-collapse: collapse;">
  <tr>
    <th style="border: 1px solid black;"><b>Dimension</b></th>
    <th style="border: 1px solid black;"><b>Context Window Message Compression</b></th>
    <th style="border: 1px solid black;"><b>Memory compression in RAG</b></th>
  </tr>
  <tr>
    <td style="border: 1px solid black;">Hoofddoelstellingen</td>
    <td style="border: 1px solid black;">Token Overloop voorkomen, kosten verlagen en efficiëntie verhogen.</td>
    <td style="border: 1px solid black;">"Retrieval Contamination" voorkomen, de kwaliteit van zoekresultaten verbeteren en de logische consistentie waarborgen</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Verwerking</td>
    <td style="border: 1px solid black;">De originele dialoog transcripties op de tijdlijn</td>
    <td style="border: 1px solid black;">Semantisch vergelijkbare onafhankelijke feiten fragmenten in de vectordatabase. </td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Methode</td>
    <td style="border: 1px solid black;">Truncated history + scrolling summary</td>
    <td style="border: 1px solid black;">Similarity clustering + fact aggregation</td>    
  </tr>
  <tr>
    <td style="border: 1px solid black;">Uitvoering Tijdstip</td>
    <td style="border: 1px solid black;">Tijdens een lopend gesprek (realtime, synchrone interceptie)</td>
    <td style="border: 1px solid black;">Tijdens daluren (achtergrond, asynchrone batchverwerking)</td>    
  </tr>
</table>

**Scenario Summary (Episodic Summary)**

De beperking van "Memory based on facts":

In de praktijk van Agent Engineering heeft "Memory based on facts" slecht bij het afhandelen van complexe en tijdrovende taken. Geheugencompressie kan leiden tot verlies van details. Het gebruik slechts "Memory based on facts" in Agent Engineering ontmoet twee veelvoorkomende pijnpunten: 
- Vast komen te zitten in een "Troubleshooting loop" (Loops in het oplossen van problemen).
Aanname: gebruiker zoekt een oplossing voor een complex probleem. Agent stelt "Oplossing A" voor. De gebruiker is ontevreden. Agent stelt "Oplossing B" voor. De gebruiker is nog steeds ontevreden. 
Tijdens dit proces werd het aantal tokens overschreden. Contextcompressie is automatisch ingeschakeld. Het proces voor het genereren van "Oplossing A" is vereenvoudigd tot "Fact A".
Wanneer de agent een andere oplossing probeert te genereren, verwijst hij naar "Fact A". Maar het zal nog steeds een vergelijkbare oplossing bieden, omdat "Fact A" te weinig informatie bevat. De agent weet alleen dat "Oplossing A" mislukt is, maar weet niet waarom.   
Het proces is in een oneindige lus terechtgekomen.
![Event Stream](/assets/images/event_stream.jpg "Event Stream")


- De functionaliteit "Breakpoint resum" werkt extreem slecht. Het ontwikkelen van complexe logica kan soms lastig zijn om in één dag af te ronden. De taak wordt op vrijdag na het werk onderbroken. Of als de gebruiker per ongeluk andere taken heeft uitgevoerd binnen dezelfde Agent-sessie.
Wanneer ze op maandag terugkeren, herinnert de Agent zich alleen nog "we waren bezig met het schrijven van een identiteitsverificatiesysteem" (het feit).
De Agent weet niet "op welke specifieke tak we vastliepen vóór vrijdag", waardoor moeten gebruikers veel tijd besteden aan het opnieuw vinden van het breekpunt.


Oplossing: Event Stream

Complexe scenario's vragen om complexe tools. "Event Stream and Episodic Summary" is een geheugentechniek die specifiek is ontworpen voor complexe en langdurige taken.

Event Stream is een gedetailleerde reeks van elementaire acties die op het onderliggende systeem worden vastgelegd, met absolute tijdstempels.

De stroom heeft de volgende kenmerken:

1. Kenmerken: Hoge frequentie, objectief en niet gecomprimeerd.

2. Inhoud: Bevat niet alleen wat de gebruiker heeft gedaan, maar ook welke tools de agent heeft aangeroepen en welke foutmeldingen het systeem heeft geretourneerd.

Tijdens de werking van een agent loopt "Event Stream" drie lagen van het systeem door:

- Interactie laag: De gebruiker klikt op de verzendknop en de agent retourneert een "Text Stream".

- Toolslaag: De agent bepaalt de invoerparameters van "Function Calling"

- Omgeving laag: Het succesresultaat dat wordt geretourneerd nadat de tool de uitvoering heeft voltooid, of systeemuitzonderingen zoals time-outs en syntaxfouten.

Het is duidelijk dat een gebeurtenisstroom een ​​gedetailleerde registratie is van de interacties tussen de gebruiker, de agent en het LLM-systeem; het is volledig en onbewerkt en vertegenwoordigt de meest eerlijke en actuele loginformatie.


Tekortkoming van "Event Stream": bevat alle details, zelfs als sommige daarvan niet direct noodzakelijk zijn.

Hoewel "Event Stram" gedetailleerd is, is deze lastig te gebruiken als referentie voor taken op de lange termijn, omdat:
1. De beschrijving te gedetailleerd is, bijna omslachtig en overbodig.
2. Er werd geen onderscheid gemaakt tussen het belang van de gebeurtenissen, waardoor het moeilijk is om primaire en secundaire gebeurtenissen van elkaar te onderscheiden.
3. Er geen uitleg wordt gegeven over hoe elke stap tot stand komt.


Oplossing: "Scenario Summary" ("Episodic Summary")

"Scenario Summary" kan de volgende fields bevatten
- Categorie
- Samenvatting
- Denkproces
- Acties
- Resultaten
- Tijd (systeemtijd)
- Belangrijkheidsscore

Aanvullende informatie kan worden toegevoegd, afhankelijk van het gebruikersscenario.

Mogelijke structuur:

```
[
  {
    "kind": "episodic_memory",
    "key": "key_string"
    "narrative": "Gedetailleerde informatie: Bevat de oorzaak, het proces (wat is er geprobeerd) en het resultaat (succes/mislukking/in behandeling).",
    "score": 8,
    "action": ["Opgesteld actieplan A", "Opgesteld actieplan B"],
    "metadata": {"topic": "technische onderwerpen"},
    "timestamp": "ISO time"
  }
]
```

In "Scenario Summary" speelt "Belangrijkheidsscore (score)" een cruciale rol. Dit kan worden vastgesteld aan de hand van "prompt", bijvoorbeeld: 

```
PROMPT = """
<StandardForImportanceScore>
(importance_score)
- 1-3 points: Casual conversation, simple queries
- 4-7 points: Ordinary configuration modifications, smooth code writing
- 8-10 points: Troubleshooting obstacles, major architectural changes, unresolved serious bugs
</StandardForImportanceScore>
"""
```


JSON is een praktische datastructuur voor "Scenario Summary".



(...)


