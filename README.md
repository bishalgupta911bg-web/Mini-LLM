# Groq Assistant

A Streamlit chat app powered by Groq and LangChain. Ask general questions or request arithmetic calculations; the assistant can use a built-in calculator tool.

## Requirements

- Python 3.9 or newer
- A Groq API key
- A Groq model ID available to your account

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install the dependencies:

   ```powershell
   pip install -r requirement.txt
   ```

3. Create a `.env` file in the project directory:

   ```env
   GROQ_API_KEY=your_groq_api_key
   GROQ_MODEL=your_groq_model_id
   ```

   Keep your API key private and do not commit `.env` to source control.

## Run

Start the app from the project directory:

```powershell
streamlit run app.py
```

Streamlit will print a local URL to open in your browser. Use **New chat** to clear the conversation.