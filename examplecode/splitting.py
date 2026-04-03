from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter

# Maekdown  file
markdown_text = """
# Function calling

## 1. About
Function calling gives models access to new functionality and data they can use to follow instructions and respond to prompts.

## 2. How it works
### 2.1 Tools - functionality we give the model
A function or tool refers in the abstract to a piece of functionality that we tell the model it has access to. As a model generates a response to a prompt, it may decide that it needs data or functionality provided by a tool to follow the prompt's instructions.

### 2.2 You could give the model access to tools that:
Anything else you'd like the model to be able to know or do as it responds to a prompt...
"""

# --- Step 1: Split by Markdown headings ---

# Tell the program which heading levels we want to identify and give them names.
headers_to_split_on = [
    ("#", "Heading level 1"),     # identify # 
    ("##", "Heading level 2"),    # identify ##
    ("###", "Heading level 3"),   # identify ###
]

# initialize the maekdown splitter
markdown_splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=headers_to_split_on,
    strip_headers=False # Keep the # symbols in the text (you can set this to True if you don't want them).
)

# Step 1 split
md_header_splits = markdown_splitter.split_text(markdown_text)

# --- Step 2：secondary split by character length ---
# If the content under a certain heading is particularly long (for example, exceeding the 512-character limit of bge-small), it needs to be further split.
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=400,
    chunk_overlap=50
)

# Split structured data (use split_documents)
final_splits = text_splitter.split_documents(md_header_splits)

# --- View Results ---
print(f"Split into {len(final_splits)} chunks\n")

for i, doc in enumerate(final_splits):
    print(f"---Chunk {i+1} ---")
    print(f"📝 Content: {doc.page_content.strip()}")
    # In addition to splitting, it also generates very critical metadata.
    print(f"🏷️ Label(Metadata): {doc.metadata}\n")