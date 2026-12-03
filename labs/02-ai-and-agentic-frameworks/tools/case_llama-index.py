from llama_index.core import Document
from llama_index.core.node_parser import SentenceSplitter
d = Document(text="Joins combine tables. "*60, metadata={"file":"week2.md"})
nodes = SentenceSplitter(chunk_size=64, chunk_overlap=8).get_nodes_from_documents([d])
print(len(nodes)>1, nodes[0].metadata["file"])
