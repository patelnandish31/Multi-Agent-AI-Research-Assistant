# AI Research Assistant using LangGraph Multi-Agent System

An intelligent **Multi-Agent AI Research Assistant** built with **LangGraph**, **LangChain**, **Google Gemini 2.5 Flash**, and **Tavily Search API** that automates the complete research workflow—from searching the web to generating high-quality research reports with automatic quality evaluation and iterative refinement.

---

## Features

-  AI-powered web research using Tavily Search API
-  Intelligent webpage scraping with BeautifulSoup
-  Multi-Agent architecture using LangGraph
-  Google Gemini 2.5 Flash as the reasoning engine
-  Automatic professional research report generation
-  AI-based report evaluation and scoring
-  Self-improving feedback loop for report refinement
-  Modular and scalable architecture
-  ReAct Agents with tool calling
-  Structured research reports with references

---

#  Project Architecture

```
                    User Topic
                         │
                         ▼
                ┌────────────────┐
                │ Search Agent   │
                │ (Gemini +      │
                │ Tavily Search) │
                └────────────────┘
                         │
                         ▼
                ┌────────────────┐
                │ Reader Agent   │
                │ (Gemini +      │
                │ Web Scraper)   │
                └────────────────┘
                         │
                         ▼
                ┌────────────────┐
                │ Writer Agent   │
                │ (Gemini LLM)   │────────────────|
                └────────────────┘                |
                         │                        |
                         ▼                        |
                ┌────────────────┐                |
                │ Critic Agent   │                |
                │ (Gemini LLM)   │                |
                └────────────────┘                |
                         │                        |
             Score ≥ 8 ? │                        |
                 ┌───────┴────────┐               |
                 │                │               |
                Yes              No               |
                 │                │               |
                 ▼                │               |
           Final Report      Rewrite Report       |
                                  │               |
                                  └───────────────┘
```

---

#  Multi-Agent Workflow

The system consists of four specialized AI agents working together.

## 1️ Search Agent

Responsible for searching the internet for reliable information.

### Responsibilities

- Understand research topic
- Search trusted resources
- Retrieve articles
- Collect URLs
- Summarize search results

**Tool Used**

- Tavily Search API

---

## 2️ Reader Agent

Reads and extracts information from webpages.

### Responsibilities

- Visit URLs
- Remove HTML tags
- Clean webpage content
- Extract meaningful text
- Prepare research notes

**Tool Used**

- BeautifulSoup
- Requests

---

## 3️ Writer Agent

Generates a complete professional research report.

### Responsibilities

- Analyze collected research
- Organize information
- Write professional content
- Generate

- Introduction
- Key Findings
- Conclusion
- References

---

## 4️ Critic Agent

Reviews the generated report.

### Responsibilities

- Evaluate report quality
- Score the report
- Identify strengths
- Suggest improvements
- Trigger automatic rewriting when needed

---

#  Self-Improving Pipeline

Unlike traditional AI applications, this system evaluates its own output.

```
Generate Report
       │
       ▼
Evaluate Report
       │
       ▼
Score < 8 ?
   │
 ┌─┴────────────┐
 │              │
Yes             No
 │              │
 ▼              ▼
Rewrite      Final Report
```

The report is automatically regenerated until:

- Quality Score ≥ 8
- Maximum revision limit reached

---

#  Tech Stack

-----------------------------------------------
| Category          | Technologies            |
|-------------------|-------------------------|
| Language          | Python                  |
| LLM               | Google Gemini 2.5 Flash |
| Agent Framework   | LangGraph               |
| LLM Framework     | LangChain               |
| Search Engine     | Tavily Search API       |
| Web Scraping      | BeautifulSoup           |
| HTTP Client       | Requests                |
| Prompt Management | LangSmith               |
| Environment       | python-dotenv           |
-----------------------------------------------

---

#  Project Structure

```
AI-Research-Assistant/
│
├── agents.py          
├── pipeline.py        
├── tools.py      
├── .env             
├── requirements.txt
└── README.md
```

---

## Configure Environment Variables

Create a `.env` file.

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY

TAVILY_API_KEY=YOUR_TAVILY_API_KEY
```

---

#  Run the Project

```bash
python pipeline.py
```

Example

```
Enter Research Topic:

Artificial Intelligence in Healthcare
```

---

#  Sample Output

The generated report contains

```
Introduction

Key Findings

Conclusion

References
```

---

#  Future Improvements

- PDF report export
- Citation generation
- Multi-language support
- Vector database integration
- RAG support
- Memory-enabled agents
- Parallel agent execution
- Multi-LLM support

---

#  Skills Demonstrated

- Multi-Agent Systems
- LangGraph
- LangChain
- Google Gemini API
- Prompt Engineering
- LLM Applications
- Agent Orchestration
- AI Automation
- Workflow Automation
- Web Scraping
- API Integration
- State Machine Design
- Research Automation
- Python Development

---

#  Learning Objectives

This project demonstrates how to build autonomous AI systems capable of

- Planning
- Tool Calling
- Reasoning
- Information Extraction
- Report Generation
- Self Evaluation
- Iterative Improvement

using modern LLM frameworks.

---

#  Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit a Pull Request.

---

#  License

This project is released under the MIT License.