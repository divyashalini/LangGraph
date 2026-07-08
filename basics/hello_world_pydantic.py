from typing import TypedDict
from langgraph.graph import END, START, StateGraph
from util.langgraph_util import display
from pydantic import BaseModel

class HelloWorldState(BaseModel):
    message: str
    id: int = None

def hello(state: HelloWorldState):
    print(f"Hello Node: {state.message}")
    return { "message": "Hello "+state.message}

def bye(state: HelloWorldState):
    print(f"Bye Node: {state.message}")
    return { "message": "Bye "+state.message}

graph = StateGraph(HelloWorldState)
graph.add_node("hello",hello)
graph.add_node("bye",bye)

graph.set_entry_point("hello")
graph.add_edge("hello","bye")
graph.set_finish_point("bye")

runnable = graph.compile()
display(runnable)
output = runnable.invoke({"message": "Divya"})
print(output)