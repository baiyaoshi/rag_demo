import time

import streamlit as st
import os
from knowledge_base import KnowledgeBaseService
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"
st.title("知识库更新")
uploader_file=st.file_uploader(
    "请上传txt",
    type=["txt"],
    accept_multiple_files=False,
)

#防止刷新导致丢失
service=KnowledgeBaseService()
if "service" not in st.session_state:
    st.session_state["service"]=KnowledgeBaseService()

if uploader_file is not None:
    file_name=uploader_file.name
    file_type=uploader_file.type
    file_size=uploader_file.size/1024

    st.subheader(f"文件名{file_name}")
    st.text(f"大小{file_size:.2f}kb")

    text=uploader_file.getvalue().decode("utf-8")

    with st.spinner("正在载入......"):
        time.sleep(1)

        result=st.session_state["service"].upload_by_str(text,file_name)
        st.write(result)


