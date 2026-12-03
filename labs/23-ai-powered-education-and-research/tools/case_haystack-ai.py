from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever
s=InMemoryDocumentStore(); s.write_documents([Document(content="A ratio compares two quantities."),Document(content="Interest is the cost of borrowing.")])
print(InMemoryBM25Retriever(s,top_k=1).run("what is a ratio")["documents"][0].content)
