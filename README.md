
# CollegeBot – AI-Powered University Knowledge Assistant

CollegeBot is an AI-powered assistant that helps users retrieve university information, perform data analysis, and get answers through natural-language questions.

I built this project to explore how RAG and analytical processing can work together to handle different types of questions instead of relying on a single retrieval approach.

**[Live Demo – Try CollegeBot](https://college-bot.streamlit.app/)**

## Dataset

CollegeBot uses **AI-generated synthetic university data** stored in Excel files. The data simulates different university-related information and is used for testing retrieval, analytical operations, and question handling.

It does not contain actual student records or official university statistics.

## How It Works

CollegeBot has two main pipelines.

### 1. Knowledge Base Construction

This pipeline prepares the university data and stores it in the vector database. It runs when the database is initially created and whenever the source data changes.

```text
Excel Files
    ↓
Data Processing & Cleaning
    ↓
Embedding Generation
    ↓
ChromaDB Vector Database
```

The processed data is converted into embeddings using Sentence Transformers and stored in ChromaDB for retrieval.

### 2. User Query Processing

When a user asks a question, CollegeBot first identifies its type and routes it through the appropriate processing method.

```text
                 User Question
                       ↓
               Question Classification
                       ↓
       ┌───────────────┼───────────────┐
       ↓               ↓               ↓
   Retrieval       Analytical        Hybrid
       ↓               ↓               ↓
   Find Data       Pandas          Both Results
       ↓           Processing       Combined
                      ↓               ↓
           LLM Response Generation         
                       ↓               
                   Final Answer
                       
                  None → Out of Scope
```

**Retrieval:** First attempts exact-match retrieval by identifying patterns, columns, and values in the question. When no exact result is found, it uses embedding-based similarity search to retrieve relevant information from ChromaDB.

**Analytical:** Uses an LLM to convert the question into a structured analytical plan. Pandas executes the required operations and produces the result.

**Hybrid:** Combines the information retrieved by the retrieval engine with the results produced by the analytical engine. The LLM uses both to generate the final answer.

**None:** Identifies questions unrelated to the university dataset and returns an appropriate out-of-scope response.

## Technology Stack

- Python
- Streamlit
- Pandas
- ChromaDB
- Sentence Transformers
- Large Language Model (LLM) API
- Excel

## Project Highlights

- Combined exact-match retrieval and semantic similarity search.
- Built a query classification system with four processing paths.
- Integrated natural-language analytical planning with Pandas execution.
- Combined retrieval and analytical processing for complex questions.
- Deployed the application using Streamlit.

## Try It Out

**[CollegeBot – Live Application](https://college-bot.streamlit.app/)**

## About

CollegeBot is a personal project through which I explored RAG, vector databases, information retrieval, and AI-powered analytical systems.


