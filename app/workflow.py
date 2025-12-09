from .engine import WorkflowEngine

# --- 1. Define the Node Functions ---
# Each function takes the shared "state" (dict), modifies it, and returns it.

def extract_functions(state: dict) -> dict:
    """Step 1: Simulates extracting functions from code."""
    # Logic: If the string "def " exists, we assume there are functions.
    code_snippet = state.get("code", "")
    if "def " in code_snippet:
        state["functions_found"] = ["func_a", "func_b"]
    else:
        state["functions_found"] = []
    print(f"   [Node: Extract] Found {len(state['functions_found'])} functions.")
    return state

def check_complexity(state: dict) -> dict:
    """Step 2: Check complexity (mocked by length of code)."""
    code_len = len(state.get("code", ""))
    # simple rule: shorter code is less complex
    score = max(0, 100 - (code_len / 5)) 
    state["complexity_score"] = int(score)
    print(f"   [Node: Complexity] Score calculated: {state['complexity_score']}")
    return state

def suggest_improvements(state: dict) -> dict:
    """Step 3 & 4: Suggest improvements based on score."""
    score = state.get("complexity_score", 0)
    if score < 50:
        state["review_comment"] = "Too complex! Break it down."
    else:
        state["review_comment"] = "Code looks good."
    
    # We set the 'quality_score' same as complexity for this demo
    state["quality_score"] = score
    print(f"   [Node: Review] Feedback: {state['review_comment']}")
    return state

def auto_refactor(state: dict) -> dict:
    """
    Step 5 (Loop helper): Simulates fixing the code.
    We shorten the code string so the complexity score improves in the next loop.
    """
    print("   [Node: Refactor] Attempting to simplify code...")
    current_code = state.get("code", "")
    # Remove last 20 chars to simulate 'shortening' the code
    state["code"] = current_code[:-20] 
    return state

# --- 2. Build the Graph ---

def create_code_review_graph():
    graph = WorkflowEngine()
    
    # Add Nodes
    graph.add_node("extract", extract_functions, is_start=True)
    graph.add_node("complexity", check_complexity)
    graph.add_node("review", suggest_improvements)
    graph.add_node("refactor", auto_refactor)

    # Add Linear Edges (The standard path)
    graph.add_edge("extract", "complexity")
    graph.add_edge("complexity", "review")

    # Add Conditional Edge (The Loop)
    # Rule: If score < 60, go to 'refactor'. If >= 60, stop (return None).
    def quality_gate(state):
        if state.get("quality_score", 0) < 60:
            print("   -> Loop Condition: Score too low, triggering refactor.")
            return "refactor"
        print("   -> Loop Condition: Score passed! Workflow ending.")
        return None

    graph.add_conditional_edge("review", quality_gate)
    
    # Close the loop: After refactoring, go back to check complexity again
    graph.add_edge("refactor", "complexity")

    return graph