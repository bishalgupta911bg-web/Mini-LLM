
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_core.tools import tool
import streamlit as st


# 1. Load API key
load_dotenv()


# 2. Initialize Groq LLM
llm = ChatGroq(
    model=st.secrets["GROQ_MODEL"],
    temperature=0,
    api_key=st.secrets["GROQ_API_KEY"]
)


# 3. Create a calculator tool
@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression.

    Use this tool for arithmetic calculations.
    Example: 25 * 16
    """
    try:
        # Safe basic arithmetic using restricted eval
        allowed = "0123456789+-*/(). %"

        if not all(c in allowed for c in expression):
            return "Invalid mathematical expression"

        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)

    except Exception as e:
        return f"Calculation error: {e}"


# 4. Create the AI agent
agent = create_agent(
    model=llm,
    tools=[calculator],
    system_prompt="""
    You are a helpful AI assistant.

    You can answer general questions.
    When the user asks for mathematical calculations,
    use the calculator tool.

    Explain your answers in simple language.
    """
)


# 5. Run the chat interface
st.set_page_config(
    page_title="Groq Assistant",
    page_icon="✦",
    layout="centered",
)

st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(ellipse at 50% 0%, #1e293b 0%, transparent 55%),
                #0b1120;
            color: #e2e8f0;
        }
        [data-testid="stHeader"] {
            background: transparent;
        }
        .main .block-container {
            max-width: 820px;
            padding-top: 3rem;
            padding-bottom: 8rem;
        }
        .app-title {
            color: #f8fafc;
            font-size: 2rem;
            font-weight: 750;
            letter-spacing: -0.04em;
            margin-bottom: 0.25rem;
        }
        .app-subtitle {
            color: #94a3b8;
            margin-bottom: 1.5rem;
        }
        [data-testid="stChatMessage"] {
            background: #111b2d;
            border: 1px solid #263449;
            border-radius: 16px;
            padding: 1rem;
        }
        [data-testid="stChatInput"] textarea {
            background: #111b2d;
            border-color: #334155;
        }
        [data-testid="stChatInput"] textarea:focus {
            border-color: #818cf8;
            box-shadow: 0 0 0 1px #818cf8;
        }
        .stButton button {
            border: 1px solid #334155;
            border-radius: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

header, clear_column = st.columns([5, 1])
with header:
    st.markdown('<div class="app-title">Groq Assistant</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="app-subtitle">Ask a question or work through a calculation.</div>',
        unsafe_allow_html=True,
    )
with clear_column:
    if st.button("New chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

if not st.session_state.messages:
    st.caption("Try asking: “What is 25 × 16?” or “Explain how compound interest works.”")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Message Groq Assistant..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = agent.invoke(
                    {"messages": [{"role": "user", "content": prompt}]}
                )
                answer = response["messages"][-1].content
            except Exception as exc:
                st.error(f"Could not get a response: {exc}")
            else:
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
