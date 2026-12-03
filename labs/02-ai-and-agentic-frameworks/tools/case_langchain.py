from langchain_core.prompts import ChatPromptTemplate
p = ChatPromptTemplate.from_messages([("system","Answer only from: {context}"),("human","{q}")])
for m in p.invoke({"context":"Fee is 18000.","q":"Fee?"}).to_messages():
    print(m.type, "->", m.content)
