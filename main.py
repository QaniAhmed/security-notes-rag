import copy

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma

from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

#load
loader = PyPDFLoader("notes.pdf")
pages = loader.load()
pages_copy = copy.deepcopy(pages)

#split 
splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=[
        ("#", "Title"),
        ("##", "Attack Type"),
    ]
)

splitted_pages = []

for doc in pages_copy:
    splitted_pages.extend(splitter.split_text(doc.page_content))


#Embeddings
embeddings = OpenAIEmbeddings(
    model="text-embedding-ada-002",
    openai_api_key="YOUR_API_KEY"
)

#Vector Store (Chroma)
vector_store = Chroma.from_documents(
    documents=splitted_pages,
    embedding=embeddings,
    persist_directory="./SecurityNotes"
)

vector_store_data = Chroma(
    persist_directory="./SecurityNotes",
    embedding_function=embeddings
)

#Retriever
retriever = vector_store_data.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 3}
)

#Prompt Template
prompt_text = """
Use the context below to answer the question.
If the answer is not in the context, say: "I don't know".

Context:
{context}

Question:
{question}
"""

prompt = PromptTemplate.from_template(prompt_text)

#LLM Model

model = ChatOpenAI(
    model="gpt-4o",
    openai_api_key="YOUR_API_KEY"
)

inputs = RunnableParallel({
    "question": RunnablePassthrough(),
    "context": retriever
})
#RAG chain
chain = inputs | prompt | model | StrOutputParser()
#result
result = chain.invoke("Your Qustion")
print(result)

