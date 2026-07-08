from typing import TypedDict
from langgraph.graph import END, StateGraph
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command


# Define the input state (Loan Application)
class LoanApplication(TypedDict):
    applicant_name: str
    credit_score: int
    loan_amount: float
    status: str
    decision: str


# Function to categorize loan application
def categorize_application(state: LoanApplication):
    print(f"Processing application: {state}")
    if state["credit_score"] >= 700:
        return Command(goto="approve")
    return Command(goto="review")


# Function to approve loans automatically
def approve_loan(state: LoanApplication):
    print(f"Loan approved for {state['applicant_name']} - Amount: {state['loan_amount']}")
    return Command(goto=END,update={"decision": f"Approved  {state['loan_amount']}"})


# TODO: Function to send loan applications for manual review using HITL
def manual_review(state: LoanApplication):
    value = interrupt({})
    if value.lower() == "yes":
        return Command(goto="approve")
    return Command(goto="reject")


# Function to reject loans
def reject_loan(state: LoanApplication):
    print(f"Loan rejected for {state['applicant_name']} - Amount: {state['loan_amount']}")
    return Command(goto=END,update={"decision": f"Rejected  {state['loan_amount']}"})


# Create the state graph
graph = StateGraph(LoanApplication)

# Add nodes
graph.add_node("categorization", categorize_application)
graph.add_node("approve", approve_loan)
graph.add_node("review", manual_review)
graph.add_node("reject", reject_loan)
graph.set_entry_point("categorization")

# Compile the workflow
loan_workflow = graph.compile(checkpointer=MemorySaver())

# Simulate loan applications with HITL
inputs = {"applicant_name": "Bob", "credit_score": 400, "loan_amount": 30000}
thread = {"configurable": {"thread_id": 1}}


# Initial invocation
result = loan_workflow.invoke(inputs, config=thread)
print(result)

# TODO: Handle the Interrupt and Provide Human Feedback
tasks = loan_workflow.get_state(config=thread).tasks
task = tasks[0]
credit_score = task.interrupts[0].value.get("credit_score")
loan_amount = task.interrupts[0].value.get("loan_amount")
if len(tasks) > 0:
    print(f"credit score:{result["credit_score"]}")
    print(f"loan amount:{result["loan_amount"]}")
    
    question = input("Are you sure you want to approve the loan with above details. Type yes or no: ")
    result = loan_workflow.invoke(Command(resume=question),config=thread)

# Display results
print("\n--- Final Decision ---")
print(f"{result['decision']} (Amount: {inputs['loan_amount']})")