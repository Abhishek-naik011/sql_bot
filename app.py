import streamlit as st
from groq import Groq
import os

# Get API key from environment variable
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("API key not found. Please set GROQ_API_KEY.")
    st.stop()

# Initialize client
client = Groq(api_key=api_key)

st.title("💾 SQL Bot (AI Powered)")

# Memory (store chat history)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Input
user_input = st.text_input("Ask your database question:")

if st.button("Generate SQL"):
    if user_input.strip() != "":

        # Store user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        try:
            # Send to model
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a SQL expert. Convert user questions into ONLY SQL query. Do not explain anything. Do not give multiple answers."
                    }
                ] + st.session_state.messages
            )

            reply = response.choices[0].message.content.strip()

            # Store bot reply
            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

            # Show clean SQL output
            st.code(reply, language="sql")

        except Exception as e:
            st.error(f"Error: {str(e)}")

    else:
        st.warning("Please enter a question")