import re
import time
from typing import Dict, TypedDict
from langgraph.graph import END, StateGraph, START
from agents import (build_reader_agent, build_search_agent, critic_chain, writer_chain)


class ResearchState(TypedDict):
    topic: str
    search_queries: str
    research: str
    report: str
    critique: str
    score: int
    revision_count: int


def search_node(state: ResearchState) -> Dict:
    print("\n=== [NODE] Running Search Agent ===")
    time.sleep(12)
    search_agent = build_search_agent()
    query = f"Find high-quality articles, data, and resources about: {state['topic']}. Provide a summary of facts and list the URLs."
    result = search_agent.invoke({"input": query})
    return {"search_queries": result["output"]}


def read_node(state: ResearchState) -> Dict:
    print("\n=== [NODE] Running Reader Agent ===")
    time.sleep(12)
    reader_agent = build_reader_agent()
    query = f"Using the following search notes, scrape the relevant URLs to extract deep, detailed facts for a research paper.\nNotes: {state['search_queries']}"
    result = reader_agent.invoke({"input": query})
    return {"research": result["output"]}


def writer_node(state: ResearchState) -> Dict:
    print("\n=== [NODE] Running Writer Chain ===")
    time.sleep(12)
    report = writer_chain.invoke(
        {"topic": state["topic"], "research": state["research"]}
    )
    return {"report": report}


def critic_node(state: ResearchState) -> Dict:
    print("\n=== [NODE] Running Critic Chain ===")
    time.sleep(12)
    critique = critic_chain.invoke({"report": state["report"]})

    score_match = re.search(r"Score:\s*(\d+)", critique)
    score = int(score_match.group(1)) if score_match else 5
    current_revisions = state.get("revision_count", 0)

    print(f"--- Critic Score: {score}/10 ---")
    return {
        "critique": critique,
        "score": score,
        "revision_count": current_revisions + 1,
    }


def route_critique(state: ResearchState):
    if state["score"] < 8 and state["revision_count"] < 3:
        print("-> Score is low. Routing back to Writer for revisions.")
        return "rewrite"
    else:
        print("-> Quality acceptable or revision limit reached. Ending graph.")
        return "end"


workflow = StateGraph(ResearchState)

workflow.add_node("search_agent", search_node)
workflow.add_node("reader_agent", read_node)
workflow.add_node("writer_chain", writer_node)
workflow.add_node("critic_chain", critic_node)

workflow.add_edge(START, "search_agent")
workflow.add_edge("search_agent", "reader_agent")
workflow.add_edge("reader_agent", "writer_chain")
workflow.add_edge("writer_chain", "critic_chain")

workflow.add_conditional_edges(
    "critic_chain", route_critique, {"rewrite": "writer_chain", "end": END}
)

app = workflow.compile()

# Run the Pipeline
if __name__ == "__main__":
    
    topic = input("\n Enter a Research Topic : ")
    
    initial_state = {
        "topic": topic,
        "revision_count": 0,
    }

    print("Starting Research Pipeline...")
    final_output = app.invoke(initial_state)

    print("\n================ FINAL REPORT ================")
    print(final_output["report"])
