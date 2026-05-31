from typing import TypedDict, List, Dict
from langgraph.graph import StateGraph, END
from monitor_agent import monitor_network
from analyzer_agent import analyze_traffic
from mitigation_agent import mitigate_attack
from reporter_agent import generate_report

class DDosState(TypedDict):
    samples: List[Dict]
    alerts: List[Dict]
    actions: List[Dict]
    report_file: str

def monitor_node(state: DDosState) -> DDosState:
    print("\n=== [1/4] Monitor Agent ===")
    samples = monitor_network(duration=10)
    return {**state, "samples": samples}

def analyzer_node(state: DDosState) -> DDosState:
    print("\n=== [2/4] Analyzer Agent ===")
    alerts = analyze_traffic(state["samples"])
    return {**state, "alerts": alerts}

def mitigation_node(state: DDosState) -> DDosState:
    print("\n=== [3/4] Mitigation Agent ===")
    actions = mitigate_attack(state["alerts"])
    return {**state, "actions": actions}

def reporter_node(state: DDosState) -> DDosState:
    print("\n=== [4/4] Reporter Agent ===")
    report_file = generate_report(state["samples"], state["alerts"], state["actions"])
    return {**state, "report_file": report_file}

def build_graph():
    graph = StateGraph(DDosState)
    
    graph.add_node("monitor", monitor_node)
    graph.add_node("analyzer", analyzer_node)
    graph.add_node("mitigation", mitigation_node)
    graph.add_node("reporter", reporter_node)
    
    graph.set_entry_point("monitor")
    graph.add_edge("monitor", "analyzer")
    graph.add_edge("analyzer", "mitigation")
    graph.add_edge("mitigation", "reporter")
    graph.add_edge("reporter", END)
    
    return graph.compile()

if __name__ == "__main__":
    print("Starting Multi-Agent DDoS Defense Pipeline.")
    
    initial_state = {
        "samples": [],
        "alerts": [],
        "actions": [],
        "report_file": ""
    }
    
    app = build_graph()
    final_state = app.invoke(initial_state)
    
    print(f"\nPipeline complete! Report: {final_state['report_file']}")