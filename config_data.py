from langchain_core import embeddings
from langchain_core.language_models import chat_models

md5_path="./md5.text"
collection_name="rag"
persist_directory="./chroma_db"

chunk_size=1000
chunk_overlap=100
separators=["\n\n","\n","?",".","!","？","。","！"," ","","\r\n"]

max_split_char_number=1000

similarity_threshold=2 #检索返回匹配文档数量

embedding_model="text-embedding-v4"
chat_model_name="qwen3-max"

session_config="rag"