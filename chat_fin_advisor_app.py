import streamlit as st

st.write("🚀 Streamlit started")
from financial_planner_crew import create_financial_planner_crew
st.write("🚀 Financial Planner Crew imported")

st.set_page_config(
    page_title="Finance Teacher for Indian Women",
    page_icon="💬",
    layout="centered"
)

st.title("💬 Finance Teacher Chat")
st.caption("Investment Education for Financial Independence — Indian Women")

# Initialize chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input(
    "Ask about SIPs, mutual funds, financial independence, investing as a working women or homemaker..."
)

if user_input:
    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Build conversation context
    conversation_context = "\n".join(
        f"{m['role'].capitalize()}: {m['content']}"
        for m in st.session_state.messages
    )

    # HARD DOMAIN ENFORCEMENT
    conversation_context = (
        "IMPORTANT: This system is EXCLUSIVELY for Indian women.\n\n"
        + conversation_context
    )

    with st.spinner("Creating your personalized financial guidance..."):
        crew = create_financial_planner_crew(conversation_context)
        response = crew.kickoff()

    # Store assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.markdown(response)
