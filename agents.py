import os
from dotenv import load_dotenv
from langchain_classic import hub
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.agents import AgentExecutor, create_react_agent
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langsmith import Client
from tools import scrape_url, web_search

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0,
    timeout=120,
    max_retries=5
)


client = Client()
prompt = client.pull_prompt("hwchase17/react", dangerously_pull_public_prompt=True)

def build_search_agent():
    agent = create_react_agent(llm=model, tools=[web_search], prompt=prompt)
    return AgentExecutor(
        agent=agent, 
        tools=[web_search], 
        verbose=True, 
        handle_parsing_errors=True
    )


def build_reader_agent():
    agent = create_react_agent(llm=model, tools=[scrape_url], prompt=prompt)
    return AgentExecutor(
        agent=agent, 
        tools=[scrape_url], 
        verbose=True, 
        handle_parsing_errors=True
    )

writer_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an expert research writer. Write clear, structured and insightful reports.",
        ),
        (
            "human",
            """Write a detailed research report on the topic below. 
Topic: {topic} 
Research Gathered: {research} 

Structure the report as: 
- Introduction 
- Key Findings (minimum 3 well-explained points) 
- Conclusion 
- Sources (list all URLs found in the research) 

Be detailed, factual and professional.""",
        ),
    ]
)

writer_chain = writer_prompt | model | StrOutputParser()


critic_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a sharp and constructive research critic. Be honest and specific.",
        ),
        (
            "human",
            """Review the research report below and evaluate it strictly. 
Report: {report} 

Respond in this exact format: 
Score: X/10 
Strengths: 
- ... 
- ... 
Areas to Improve: 
- ... 
- ... 
One line verdict: ...""",
        ),
    ]
)

critic_chain = critic_prompt | model | StrOutputParser()