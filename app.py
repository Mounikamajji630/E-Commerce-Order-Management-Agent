
import streamlit as st
from agent import chat_with_agent

# Page configuration
st.set_page_config(
    page_title="E-Commerce Order Assistant",
    page_icon="🛒",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
}
.main-title {
    text-align: center;
    color: #17365D;
    font-size: 32px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #555;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🛒 E-Commerce Order Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-powered Order Tracking, Cancellation & Refund Support</div>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
with st.sidebar:
    st.header("📦 Order Services")
    st.write("🔍 Track your order")
    st.write("❌ Cancel an eligible order")
    st.write("💰 Request a refund")

    st.divider()

    st.info("Enter your order ID to get started.")
    st.caption("Powered by Groq LLM + Python Tools")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! 👋 Welcome to our E-Commerce Support. How can I help you today?"
        }
    ]

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Customer input
user_input = st.chat_input("Ask about your order...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Checking your request..."):

            try:
                response = chat_with_agent(user_input)

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")

# Footer
st.divider()

st.caption(
    "E-Commerce Order Management Agent | Agentic AI + Generative AI"
)
