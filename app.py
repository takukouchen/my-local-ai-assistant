
import streamlit as st

st.title("My First Chat UI")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = []

if st.button("Clear Chat"):
    st.session_state["messages"] = []
    st.rerun()
    
# Display chat history
for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
prompt = st.chat_input("Please enter your message")

if prompt:
    # Save user message
    st.session_state["messages"].append({
        "role": "user",
        "content": prompt
    })

    # Display user message
    with st.chat_message("user"):
        st.write(prompt)

    # Generate a temporary AI response
    response = f"You said: {prompt}"

    # Save AI response
    st.session_state["messages"].append({
        "role": "assistant",
        "content": response
    })

    # Display AI response
    with st.chat_message("assistant"):
        st.write(response)
