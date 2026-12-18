from dotenv import load_dotenv
load_dotenv()

import getpass
import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import convert_to_messages
import build_graph

#from langchain.chains import create_history_aware_retriever
from langchain_classic.chains import create_history_aware_retriever

#from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

from dotenv import load_dotenv
load_dotenv()
import bs4
import requests
from langchain_core.messages import AIMessage, ToolMessage, HumanMessage
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader, TextLoader
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from typing import NotRequired
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_community.retrievers import BM25Retriever
#from langchain.retrievers import EnsembleRetriever
from langchain_classic.retrievers import EnsembleRetriever

#from langchain.chains import create_retrieval_chain
from langchain_classic.chains import create_retrieval_chain
from langchain_core.prompts import MessagesPlaceholder
#from langchain.retrievers.document_compressors import CrossEncoderReranker
from langchain_classic.retrievers.document_compressors import CrossEncoderReranker
#from langchain.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_community.cross_encoders import HuggingFaceCrossEncoder  
from pdf2image import convert_from_path
import easyocr
import numpy as np
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

import my_state

from langgraph.checkpoint.memory import MemorySaver


from langgraph.graph import MessagesState
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import tools_condition

response_model = ChatOpenAI(
    model="deepseek-chat",
    openai_api_key="sk-48ad737379f14194803a9b0a633f9916",
    openai_api_base="https://api.deepseek.com",
    temperature=0
)

def build_vectorstore_from_docs(chunks:list) -> Chroma:
    from langchain_community.embeddings import HuggingFaceEmbeddings
    embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )
    vectorstore = Chroma.from_documents(chunks, embeddings)
    return vectorstore