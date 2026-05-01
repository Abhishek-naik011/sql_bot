import streamlit as st
from groq import Groq

# Get API key safely from Streamlit secrets
try:
    api_key = st.secrets["GROQ_API_KEY"]
except:
    st.error("API key not found. Please add GROQ_API_KEY in Streamlit Secrets.")
    st.stop()

# Initialize client
client = Groq(api_key=api_key)

st.title("💾 SQL Bot (AI Powered)")

# Memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Input
user_input = st.text_input("Ask your database question:")

if st.button("Generate SQL"):
    if user_input.strip():

        # Store user message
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
                        "content": "You are a SQL expert. Return ONLY SQL query. No explanation, no text."
                    }
                ] + st.session_state.messages
            )

            reply = response.choices[0].message.content.strip()

            # Store response
            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

            # Display output
            st.code(reply, language="sql")

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a question")
