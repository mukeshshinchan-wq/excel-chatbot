import streamlit as st
import pandas as pd
from dotenv import load_dotenv
import os

# LangChain imports
from langchain_openai import ChatOpenAI
from langchain_experimental.agents import create_pandas_dataframe_agent

# Load environment variables (for local use)
load_dotenv()

st.set_page_config(page_title="Excel Analysis Chatbot", layout="wide")
st.title("📊 Excel Data Analysis Chatbot")

st.write(
    """
Upload an Excel file and ask questions like:
- What is total revenue?
- MoM growth by city
- Which store has highest cancellations?
"""
)

uploaded_file = st.file_uploader("Upload Excel file", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    st.success("Excel loaded successfully")
    st.write("### Data Preview")
    st.dataframe(df.head())

    # Read OpenAI key (Streamlit Cloud OR local)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        openai_api_key=OPENAI_API_KEY
    )

    # 🔥 LangChain Pandas Agent
    agent = create_pandas_dataframe_agent(
        llm,
        df,
        verbose=False,
        allow_dangerous_code=False
    )

    user_question = st.text_input("Ask your question")

    if user_question:
        with st.spinner("Analyzing..."):
            try:
                answer = agent.run(user_question)
                st.write("### ✅ Answer")
                st.success(answer)

            except Exception as e:
                st.error("Failed to analyze the data")
                st.exception(e)

else:
    st.info("Please upload an Excel file to begin.")
