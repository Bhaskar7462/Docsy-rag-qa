from dotenv import load_dotenv
load_dotenv()

import os
from langchain_community.document_loaders import PyPDFLoader, PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_groq import ChatGroq
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
import streamlit as st


try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
except Exception:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("Groq API key is missing!")
    st.stop()



if "document_uploaded" not in st.session_state:
    st.session_state.document_uploaded = False

if "agent" not in st.session_state:
    st.session_state.agent = None

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []


def process_document(path):
    ## loading the doccument
    loader = PyPDFDirectoryLoader(path)
    docs = loader.load()


    ## Splitting
    splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200)
    splitted_data = splitter.split_documents(docs)

    ## embedding
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"}
    )

    ## vector store

    vector_db = Chroma.from_documents(
        documents = splitted_data,
        embedding = embeddings
    )
    st.session_state.vector_store = vector_db

    ## Creating Agent
    llm = ChatGroq(model="openai/gpt-oss-20b",
                   api_key=st.secrets["GROQ_API_KEY"])

    #tool
    @tool
    def retrieve_context(query:str):
        """
        Retrieve documents relevant to a query from the Knowledge base.
        """
        context = ""
        docs = vector_db.similarity_search(query=query, k = 3)
        for doc in docs:
            context += doc.page_content + "\n\n"
        return context


    #prompt
    system_prompt = """
            You are a helpful assistant that answers questions using retrieved context. 
            My knowledge base consists of the details from the uploaded document. 
            ALWAYS use the `retrieve_context` tool for questions requiring external knowledge.
            """

    #memeory
    memory = InMemorySaver()

    #Agent
    agent = create_agent(
        model = llm,
        tools = [retrieve_context],
        system_prompt=system_prompt,
        checkpointer=memory
    )
    st.session_state.agent = agent
    st.session_state.document_uploaded = True


## document uploadation UI
if not st.session_state.document_uploaded:
    uploaded = st.file_uploader(label="Select your PDF file ",type=["pdf"], accept_multiple_files= True)
    if uploaded:
        with st.spinner("Processing..."):
            path = "./doc_files"

            os.makedirs(path, exist_ok=True)
            for file in uploaded:
                file_path = os.path.join(path, file.name)
                with open(file_path, "wb") as f:
                    f.write(file.getvalue())

            process_document(path)
            st.rerun()
# Chat UI

if st.session_state.document_uploaded and st.session_state.agent:
    for message in st.session_state.messages:
        role = message.get("role")
        content = message.get("content")
        st.chat_message(role).markdown(content)

    query = st.chat_input("Ask anything related to Document...")
    if query:
        st.session_state.messages.append({"role":"user","content":query})

        st.chat_message("user").markdown(query)
        response = st.session_state.agent.invoke(
            {"messages":[{"role":"user", "content":query}]},
            {"configurable":{"thread_id":1}}
        )

        answer = response["messages"][-1].content
        st.chat_message("ai").markdown(answer)
        st.session_state.messages.append({"role":"ai","content":answer})
