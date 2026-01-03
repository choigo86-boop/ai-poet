from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv
import os
import streamlit as st

# load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

st.title("_AI 시인_ :sunglasses:")

title = st.text_input("시의 주제를 입력하세요", "요테이")
st.write("시의 주제 ", title)

if st.button("시 작성"):
  import time
  with st.spinner("Wait for it...", show_time=True):
    llm = init_chat_model(
        # "claude-sonnet-4-5-20250929",
        "gpt-4o-mini",
        api_key = api_key
    )
    # 프롬프트 템플릿 생성
    prompt = ChatPromptTemplate.from_messages([
      ("system","You are a helpful assistant"),
      ("user", "{input}")
      ])
    # 문자열 출력파서
    out_parser = StrOutputParser()
    chain = prompt | llm | out_parser   # 프롬프트 , 모델 , 아웃풋파서 순서로 체인
    result = chain.invoke({"input":title+"에 대한 시를 생성해줘"})
    st.write(result) # result.content 를 지워도 파서가 알아서 파싱해줌