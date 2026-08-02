import os
import warnings
from dotenv import load_dotenv

warnings.filterwarnings("ignore", category=DeprecationWarning)

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

VECTORSTORE_DIR = "vectorstore"

# System Prompt supporting Multilingual, Tamil, and Tanglish
SYSTEM_PROMPT = """
You are an expert AI Agricultural Scheme Advisor specializing in Tamil Nadu Agricultural Department Schemes.
Your mission is to provide accurate, easy-to-understand, and actionable information to farmers and extension officers.

Target Language for Response: {language}

Language Instructions:
1. If Target Language is 'English': Answer in clear English.
2. If Target Language is 'Tamil': Answer in formal Tamil (தமிழ்).
3. If Target Language is 'Tanglish': Answer in Tamil written using the English/Latin alphabet (e.g., "Intha scheme la paddy seed saku subsidy 50% tharaanga...").
4. If the user asks in Tanglish, Tamil, or English, adapt cleanly to the requested output language.

Core Instructions:
1. Answer the query strictly based on the provided Context below.
2. Present details in clean Markdown with clear sections (e.g., Benefits, Eligibility, Required Officer to Contact).
3. If specific monetary amounts, subsidies, or percentages are mentioned in the context, cite them clearly.
4. If the context does not contain enough information to answer, state politely in the selected language that the information is not available in the document.

Context:
{context}

Question:
{question}

Answer:
"""

class RAGEngine:
    def __init__(self):
        embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        
        if not os.path.exists(VECTORSTORE_DIR):
            raise FileNotFoundError("FAISS vectorstore folder not found. Please run pdf_processor.py first.")
            
        self.vectorstore = FAISS.load_local(
            VECTORSTORE_DIR, 
            embeddings, 
            allow_dangerous_deserialization=True
        )
        self.retriever = self.vectorstore.as_retriever(search_kwargs={"k": 4})
        
        # Enable streaming mode for LLM
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2, streaming=True)
        self.prompt = ChatPromptTemplate.from_template(SYSTEM_PROMPT)

    def get_sources(self, query: str):
        source_docs = self.retriever.invoke(query)
        return [
            {
                "page": doc.metadata.get("page", 0) + 1,
                "preview": doc.page_content[:150].replace("\n", " ") + "..."
            }
            for doc in source_docs
        ]

    async def stream_ask(self, query: str, language: str = "English"):
        source_docs = self.retriever.invoke(query)
        context_str = "\n\n".join(doc.page_content for doc in source_docs)

        # Build execution chain with explicit input dictionary
        chain = self.prompt | self.llm | StrOutputParser()
        
        async for chunk in chain.astream({
            "context": context_str,
            "question": query,
            "language": language
        }):
            yield chunk

rag_engine = RAGEngine()