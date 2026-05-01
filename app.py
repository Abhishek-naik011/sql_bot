import streamlit as st
from groq import Groq
import os

# Get API key from environment variable
api_key = st.secrets["GROQ_API_KEY"]

if not api_key:
    st.error("API key not found. Please set GROQ_API_KEY.")
    st.stop()

# Correct initialization
client = Groq(api_key=api_key)

st.title("💾 SQL Bot (AI Powered)")

# Memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Input
user_input = st.text_input("Ask your database question:")

if st.button("Generate SQL"):
    if user_input.strip() != "":

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "system",
                        "content": "Convert user input into ONLY SQL query. No explanation."
                    }
                ] + st.session_state.messages
            )

            reply = response.choices[0].message.content.strip()

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

            st.code(reply, language="sql")

        except Exception as e:
            st.error(f"Error: {str(e)}")

    else:
        st.warning("Please enter a question")
