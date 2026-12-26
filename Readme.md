# LangGraph Learning Repository

A practical, hands-on repository for learning LangGraph from basic concepts to
more advanced agent workflows.

## What You'll Learn

- Building stateful graph-based applications
- Defining nodes and edges
- Managing shared application state
- Adding conditional routing and loops
- Creating AI agents with tools
- Implementing persistence and human-in-the-loop workflows

## Prerequisites

- Python 3.10 or newer
- A virtual environment tool such as `venv`
- An API key for the LLM provider used in your examples

## Setup

Clone the repository and enter the project directory:

```bash
git clone <repository-url>
cd langGraph
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install LangGraph and LangChain dependencies:

```bash
pip install --upgrade pip
pip install langgraph langchain-core
```

Create a local `.env` file and add the credentials required by your example.
Never commit this file or any API key.

## Running Examples

Run Python examples from the project root:

```bash
python path/to/example.py
```

Use Jupyter Notebook when notebook examples are added:

```bash
pip install jupyter
jupyter notebook
```

## Project Structure

The repository may include examples organized by topic. A typical structure is:

```text
langGraph/
|-- examples/       # Runnable LangGraph applications
|-- notebooks/      # Interactive tutorials
|-- Readme.md
`-- .gitignore
```

## Environment Variables

Common provider variables include:

```env
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
LANGSMITH_API_KEY=your-langsmith-api-key
LANGSMITH_TRACING=true
```

Only add the variables required by the example you are running.

## Useful Resources

- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangChain documentation](https://python.langchain.com/docs/introduction/)
- [LangSmith documentation](https://docs.langchain.com/langsmith/)

## Contributing

1. Create a branch for your changes.
2. Keep examples small and easy to run.
3. Do not include credentials or generated environments.
4. Add clear comments for important graph state and routing behavior.

