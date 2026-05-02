from langchain_classic.chains import conversation
from langchain_classic.schema import retriever, prompt_template
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, format_document, MessagesPlaceholder
from langchain_community.chat_models import ChatTongyi
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda
from langchain_core.documents import Document
from vector_stores import VectorStoreService
from dotenv import load_dotenv
load_dotenv()
from  file_history_store import get_history

import config_data as config

def print_prompt(prompt):
    print("------------------------------------------------")
    print(prompt.to_string())
    print("------------------------------------------------")
    return prompt

class RagService:
    def __init__(self):
        self.vector_service=VectorStoreService(
            embedding=DashScopeEmbeddings(
                model=config.embedding_model,
            )
        )
        self.prompt_template=ChatPromptTemplate.from_messages(
            [
                ("system","以我所知资料为主，回答用户问题"
                "简洁专业，参考资料{context}"),
                ("system","提供用户对话历史记录，如下"),
                MessagesPlaceholder("history"),
                ("user","请回答用户提问：{input}")
            ]
        )
        self.chat_model=ChatTongyi(
            model=config.chat_model_name
        )
        self.chain=self.__get_chain()

    def __get_chain(self):
        retriever=self.vector_service.get_retriever()

        def format_document(docs:list[Document]):
            if not docs:
                return "无参考资料"
            formatted_str=""
            for doc in docs:
                formatted_str+=f"文档片段:{doc.page_content}\n文档元数据:{doc.metadata}\n\n"
                return formatted_str

        def format_for_retriever(value:dict)->dict:
            return value["input"]

        def format_for_prompt_template(value):
            new_value={}
            new_value["input"]=value["input"]["input"]
            new_value["context"]=value["context"]
            new_value["history"]=value["input"]["history"]
            return new_value


        chain=(
            {
                "input":RunnablePassthrough(),
                "context":RunnableLambda(format_for_retriever) |retriever | format_document
            } | RunnableLambda(format_for_prompt_template)|self.prompt_template|print_prompt| self.chat_model | StrOutputParser()
        )

        conversation_chain= RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history",
        )

        return conversation_chain

if __name__=="__main__":
    #session_id配置
    session_config={
        "configurable":{
            "session_id":"user001"
        }
    }
    res=RagService().chain.invoke({"input":"你给我推荐过什么"},session_config)
    print(res)