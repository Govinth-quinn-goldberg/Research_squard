# ResearchSquad 

**An AI-powered Multi-Agent Research Assistant**

ResearchSquad is a Python-based project that uses AI agents to research topics, verify factual claims, and generate structured research reports.

## Current Features

- **Research Agent:** Searches the internet and gathers information about a given topic.
- **Fact Checker:** Extracts important claims and independently searches for supporting evidence.
- **Writer Agent:** Combines research findings and verification results to generate a structured report.
- **Reviewer Agent:** Planned – reviews the final report for quality, accuracy, and completeness.

## Tech Stack

- Python
- Ollama
- Llama 3.2 (Local LLM)
- Tavily Search API

## Project Structure

```text
ResearchSquad/
├── agents/
│   ├── research_agent.py
│   ├── fact_checker.py
│   ├── writer_agent.py
│   └── reviewer_agent.py
├── tools/
│   └── web_search.py
├── reports/
├── main.py
├── requirements.txt
├── .env
└── .gitignore
```

## Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Install Ollama and download the model:

```bash
ollama pull llama3.2:3b
```

5. Create a `.env` file in the project root:

```env
TAVILY_API_KEY=your_api_key_here
```

6. Run the project:

```bash
python main.py
```

## Security

API keys and environment variables are stored locally in `.env` and excluded from Git using `.gitignore`.

## Project Status

Currently under development. The Research, Fact Checker, and Writer agents are being implemented.

## Future Improvements

- Improve claim verification and source reliability.
- Optimize API usage.
- Explore multi-LLM orchestration.