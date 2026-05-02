import os
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"
import streamlit as st
import time
from rag import RagService
import config_data as config

st.title("🎬 动画推荐官")
st.divider()


if "message" not in st.session_state:
    st.session_state["message"] = [{"role": "assistant", "content": "你好，有什么可以帮助你？"}]
if "rag" not in st.session_state:
    st.session_state["rag"] = RagService()

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])



prompt = st.chat_input()

if prompt:

    #在页面输出用户的提问
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role": "user", "content": prompt})

    with st.spinner("AI思考中..."):
        langchain_config = {"configurable": {"session_id": config.session_config}}

        raw_res = st.session_state["rag"].chain.invoke({"input": prompt}, config=langchain_config)
 
        if isinstance(raw_res, dict) and "answer" in raw_res:
            res = raw_res["answer"]
        else:
            res = str(raw_res)

        st.chat_message("assistant").write(res)
        st.session_state["message"].append({"role": "assistant", "content": res})