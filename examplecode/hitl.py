"""
example of LangGraph:
Memory, Node, State, Edge, Checkpionter and Interrupt (Human-in-the-loop).


"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

# 1. define state
class AgentState(TypedDict):
    transfer_amount: int
    recipient: str
    status: str

# 2. define node a
def prepare_transfer_node(state: AgentState):
    print("-> [Node A: prepare] verifying transfer details...")
    # simulated transfer details
    return {"transfer_amount": 1000, "recipient": "Jan", "status": "pending_approval"}

def execute__transfer_node(state: AgentState):
    print(f"-> [Node B: execute] transfer {state['transfer_amount']} to {state['recipient']}")
    return {"status": "completed"}

# Assembly graph
workflow = StateGraph(AgentState)
workflow.add_node("prepare", prepare_transfer_node)
workflow.add_node("execute", execute__transfer_node)

workflow.add_edge(START, "prepare")
workflow.add_edge("prepare", "execute")
workflow.add_edge("execute", END)

# 4. import Checkpointer, If a status (by checkpointer) is saved, the current operation can be interrupted.
memory = MemorySaver()

# key point 1: the process is interrupted before the "execute" node.
app = workflow.compile(
    checkpointer=memory,
    interrupt_before=["execute"] # the operation will immediately interrupt when it encounters an "execute" node.
)

# run graph and waiting for manual approval
if __name__=="__main__":
    # define Thread ID
    config = {"configurable": {"thread_id": "transfer_task_001"}}

    print("\n--- phase 1: Agent preparing")
    # starting from the initial state
    app.invoke({"transfer_amount": 0, "recipient": ""}, config=config)

    # graph pause
    print("\n[system prompt] the execution of the graph has been suspended")

    # view current state
    current_state = app.get_state(config)
    print(">>> current state: ", current_state.values)
    print(">>> next execution node: ", current_state.next) # "execute"

    # simulated the process of manual approval
    print("\n--- phase 2: Manual approval")
    human_input = input(f"waring: AI is preparing to transfer {current_state.values['recipient']} to {current_state.values['transfer_amount']} €. Do you agree?(y/n): ")

    if human_input.lower() == 'y':
        print("\n--- phase 3: once human consent is obtained, the process will continue.")
        # key point 2: passing in None will continue execution of the process of the current thread
        app.invoke(None, config=config)
        print("\n[system] all tasks have been completed.")
    else:
        print("\n--- phase 3: Human refused, so the transfer was cancelled.")
        # In a project, the state can be reseted of the process can be stopped.





