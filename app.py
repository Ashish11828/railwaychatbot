import os
import streamlit as st
from groq import Groq

st.set_page_config(page_title="Railway Chatbot")
st.title("Railway AI Chatbot 🚆")

client = Groq(api_key=os.environ["GROQ_API_KEY"])

prompt = st.chat_input("Ask about railways")

if prompt:
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=1024
        )

        st.write(response.choices[0].message.content)