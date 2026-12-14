from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

class State(TypedDict):
    number: int
    attempts: int
    status: Literal["Start","Success", "Failed", "Retry"] 


def process(state: State) -> Command[Literal["__end__", "process"]]:

    new_number = state["number"] + 1
    new_attempts = state["attempts"] + 1

    if new_number >= 5:
        return Command(
            update={
                "number": new_number,
                "attempts": new_attempts,
                "status": "Success"
            },
            goto=END
        )

    elif new_attempts >= 3:
        return Command(
            update={
                "number": new_number,
                "attempts": new_attempts,
                "status": "Failed"
            },
            goto=END
        )

    return Command(
        update={
            "number": new_number,
            "attempts": new_attempts,
            "status": "Retry"
        },
        goto="process"
    )



builder = StateGraph(State)

builder.add_node("process", process)

builder.add_edge(START, "process")



graph = builder.compile()

result = graph.invoke({
    "number" : 2,
    "attempts": 0,
    "status": 'Start'
})

print(result)