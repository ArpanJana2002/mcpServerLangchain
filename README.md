## MCP Server + LangChain Client Demo

This project is a minimal demo of:

- **MCP servers** (math and weather) built with `fastmcp`
- A **LangChain / LangGraph agent** that connects to those MCP servers via `langchain-mcp-adapters`
- A **Groq chat model** used as the LLM backend

### Project Layout

- `mathserver.py` – MCP server exposing simple math tools (`add`, `multiply`, `divide`) over `stdio`
- `weather.py` – MCP server exposing a simple `get_weather(city)` tool over HTTP
- `client.py` – Async Python script that:
  - Connects to both MCP servers using `MultiServerMCPClient`
  - Loads their tools as LangChain tools
  - Builds a ReAct-style agent with `ChatGroq`
  - Asks the model: “What is 10 + 20?”
- `main.py` – Simple entrypoint placeholder

### Requirements

- Python 3.12 (matching `.python-version`)
- A **Groq API key**
- Recommended: a virtual environment (e.g. `.venv/`)

Install Python dependencies (inside your venv):

```bash
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_real_groq_api_key_here
```

`.env` is already ignored by git via `.gitignore`.

### Running the MCP Servers

- **Math MCP server** (stdio):

```bash
python mathserver.py
```

- **Weather MCP server** (HTTP on port 8000):

```bash
python weather.py
```

Make sure the weather server is running and reachable at `http://localhost:8000/mcp` before starting the client.

### Running the Client Agent

In another terminal (with env vars loaded and deps installed):

```bash
python client.py
```

You should see output similar to:

```text
math_response:  The answer is 30
```

### Notes

- The Groq model ID used in `client.py` is **`llama-3.1-8b-instant`**, which replaces the deprecated `llama3-8b-8192`.
- If you change model IDs or add more MCP tools, the client will automatically discover them via `client.get_tools()`.
