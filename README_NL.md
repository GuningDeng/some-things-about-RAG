# Some things about RAG (Retrieval Augmented Generation)

Essentiële termen uit het LLM(Large language Model): 
Text computation, Vector, Vectorization, Word/Token Embedding, Sentence Embedding.

**Twee methoden voor "Text computation"**

![Two methods for text computation](/assets/images/text_computation.jpg "Text computation")

**RAG**

![RAG process](/assets/images/rag_process.jpg "RAG")


**A Workflow of RAG**

![Woekflow](/assets/images/workflow.jpg "RAG")


### Kernconcepten in de ontwikkeling van AI agent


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


(...)


