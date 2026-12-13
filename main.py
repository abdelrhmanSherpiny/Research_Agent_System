from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    number: int
    attempts: int
    status: Literal["Start","Success", "Failed", "Retry"] 


def process (state: State):

    new_number = state["number"] + 1
    new_attempts = state["attempts"] + 1

    if state["number"] >= 5:
        new_status = 'Success'
    elif state["attempts"] >= 3:
        new_status = 'Failed'
    else:
        new_status = 'Retry'


    return {
        "number": new_number,
        "attempts": new_attempts,
        "status": new_status
    }

def route(state:State):
    if state["status"] == 'Success':
        return END 
    if state["status"] == 'Failed':
        return END

    return "process"




builder = StateGraph(State)

builder.add_node("process", process)

builder.add_edge(START, "process")

builder.add_conditional_edges("process", route, ["process", END])

graph = builder.compile()

for update in graph.stream({
    "number" : 2,
    "attempts": 0,
    "status": 'Start'
}):
    print(update)