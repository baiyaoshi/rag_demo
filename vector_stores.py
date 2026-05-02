import os
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"
from dotenv import load_dotenv
load_dotenv()

from langchain_chroma import Chroma
from langchain_classic.schema import retriever
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.vectorstores import DashVector

import config_data as config

class VectorStoreService:
    def __init__(self,embedding):
        """embedding:嵌入模型传入"""
        self.embedding=embedding
        self.vector_store=Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,
            persist_directory=config.persist_directory
        )

    def get_retriever(self):
        """可加入链的向量检索器"""
        return self.vector_store.as_retriever(search_kwargs={"k":config.similarity_threshold})

if __name__ == "__main__":

    retriever= VectorStoreService(DashScopeEmbeddings(model="text-embedding-v4")).get_retriever()
    res=retriever.invoke("动画推荐")
    print(res)