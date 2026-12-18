import getpass
import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import convert_to_messages
import build_graph
import build_vectorstore
from langchain.chains import create_history_aware_retriever
from langchain_neo4j import Neo4jGraph

from langchain.chains.combine_documents import create_stuff_documents_chain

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
from langchain.retrievers import EnsembleRetriever

from langchain.chains import create_retrieval_chain
from langchain_core.prompts import MessagesPlaceholder
from langchain.retrievers.document_compressors import CrossEncoderReranker
from langchain.retrievers import ContextualCompressionRetriever
from langchain_community.cross_encoders import HuggingFaceCrossEncoder  
from pdf2image import convert_from_path
import easyocr
import numpy as np
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

import my_state
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver


from langgraph.graph import MessagesState
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import tools_condition
import build_graph



response_model = ChatOpenAI(
    model="deepseek-chat",
    openai_api_key="sk-67e6ee0a18544ddcaf4c4de3d26c6717",
    openai_api_base="https://api.deepseek.com",
    temperature=0
)



#use llm to extract key words/key logics from existed knowledge graph
#1. llm 从原chunks中抽取关键词，再进行检索

"""prompt = ChatPromptTemplate.from_messages([
    ("system", 
     "从以下刑侦案件文本中抽取以下各部分关键信息，"
     "凶手与被害人的关系，作案动机，人证，物证，作案手法，涉案人物身份，案发地点"
     "对每一部分的关键信息进行描述性的概括，也就是模糊过于具体的细节。"
     "文本：{text}"
     "返回形式： 将每部分进行过描述性概括后的关键信息总结成不超过3个的关键短句或关键词，"
     "同时确保每个短句或短词能够与其在整个案件中的定位联系起来，不只是名词，前接上”（部分类型）为“，例如”作案动机为同学间矛盾“，"
     "并只把全部分的关键词或关键短句（不要带任何类型名或各类标点符号）放到回复里，以空格间隔")
])"""

prompt = ChatPromptTemplate.from_messages([
    ("system", 
     "从以下文本中自动识别关键维度，并对每个维度进行模糊概括，去除过于具体的细节。"
     "每个维度输出一个关键短句，格式为'维度名为xxx'。"
     "所有短句用空格间隔，只输出短句，不要其他内容。"),
    ("human", "{text}")
])


keywords_str = response_model.invoke(prompt.format_messages(text= chunks.content)).content
#理想格式：["作案动机为XX", "人证为XX"]
keywords = [k.strip() for k in keywords_str.split(" ")]

map = {}
for k in keywords:
    #网页检索一次
    urls = []

    map[k].add(urls)

#过滤出最高的五个网页
results = []



result = build_graph.neo4j_graph.query("""
        MATCH (e:Entity)
        WHERE e.name CONTAINS $keyword
        OPTIONAL MATCH (e)-[r]->(related)
        RETURN e.name, e.type, e.description, r.type, related.name
    """, params={"keyword": })
     

    




    #选取最贴合的n个
    
#web_search, results 存储webpages的链接
web_results = []
    



def build_chunks_from_html(html: str):
    """
    HTML → clean → structure → chunks
    """

    # 1. 清洗（直接提纯文本）
    text = clean_html(html)

    if not text:
        return []

    # 2. 可选：结构化（如果你想保留标题）
    sections = extract_structured_text(html)

    all_chunks = []

    # 3. 每个 section 再切块
    for sec in sections:
        title = sec["title"]
        content = sec["content"]

        chunks = split_chunks(content)

        for chunk in chunks:
            all_chunks.append({
                "text": f"{title}\n{chunk}",
                "metadata": {
                    "title": title
                }
            })

    return all_chunks




