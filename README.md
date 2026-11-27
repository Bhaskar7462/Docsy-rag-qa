# 📄 Docsy – AI-Powered Document Question Answering System

Docsy is an AI-powered document question-answering application built using **Retrieval-Augmented Generation (RAG)**. It allows users to upload PDF documents and ask questions about their content, receiving context-aware answers using Large Language Models (LLMs).

Instead of manually searching through lengthy documents, users can interact with their documents through a simple conversational interface.

## ✨ Features

- **PDF Upload:** Upload one or multiple PDF documents.
- **Document Processing:** Extract and split document text into smaller chunks.
- **Semantic Search:** Retrieve relevant information based on the meaning of user queries.
- **Vector Database:** Store document embeddings using ChromaDB.
- **AI-Powered Answers:** Generate context-aware responses using the Groq API.
- **Interactive Chat Interface:** Ask questions and receive answers through Streamlit.
- **RAG Architecture:** Ground responses in retrieved document context.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| LangChain | Document processing and RAG pipeline |
| ChromaDB | Vector database |
| Hugging Face | Text embedding generation |
| Sentence Transformers | Semantic embeddings |
| Groq API | LLM-powered response generation |
| PyPDF | PDF document processing |

## 🏗️ How It Works

Docsy follows a Retrieval-Augmented Generation (RAG) workflow:

1. **Document Upload:** Users upload PDF documents.
2. **Text Extraction:** Extract text from uploaded PDFs using document loaders.
3. **Text Chunking:** Split extracted text into smaller, overlapping chunks.
4. **Embedding Generation:** Convert text chunks into vector embeddings using Sentence Transformers.
5. **Vector Storage:** Store embeddings in ChromaDB.
6. **Semantic Retrieval:** Search for the most relevant document chunks when a user asks a question.
7. **Answer Generation:** Pass retrieved context to the LLM through Groq to generate a relevant response.

## 🔄 System Architecture

```text
          User
            |
            v
      Upload PDF Files
            |
            v
      Text Extraction
            |
            v
       Text Chunking
            |
            v
    Embedding Generation
            |
            v
        ChromaDB
            |
            |
       User Query
            |
            v
    Semantic Retrieval
            |
            v
   Relevant Document Chunks
            |
            v
       Groq LLM
            |
            v
    Generated Answer
            |
            v
      Streamlit UI
```

## 📂 Project Structure

```text
Docsy/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
└── doc_files/
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Bhaskar7462/-RAG-Question-Answering.git
```

### 2. Navigate to the Project Directory

```bash
cd -RAG-Question-Answering
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Linux / macOS**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🚀 Deployment

Docsy is deployed using **Streamlit Community Cloud**.

Upload your PDF documents and start asking questions directly through the web application.

## 🔮 Future Enhancements

- Support for additional document formats such as DOCX and TXT.
- Conversation history and persistent chat sessions.
- Improved document management.
- Source citations and page references in generated answers.
- Support for multiple LLM providers.
- Enhanced retrieval and response evaluation.

## 👨‍💻 Author

**Kumar Bhaskar**

B.Tech | Computer Science and Engineering (AI & ML)

IMS Engineering College, Ghaziabad

## 📜 License

This project is intended for educational and learning purposes. You may adapt and extend it with appropriate attribution.
