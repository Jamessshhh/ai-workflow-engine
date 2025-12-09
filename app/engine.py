import inspect
from typing import Dict, Any, Callable, Optional, List

# Define types for better readability
State = Dict[str, Any]
NodeFunction = Callable[[State], State]
ConditionFunction = Callable[[State], str]

class WorkflowEngine:
    """
    A simple graph engine that executes nodes, manages state, 
    and handles transitions (linear, conditional, and loops).
    """
    def __init__(self):
        self.nodes: Dict[str, NodeFunction] = {}
        self.edges: Dict[str, str] = {}  # Simple map: "node_a" -> "node_b"
        self.conditions: Dict[str, ConditionFunction] = {} # "node_a" -> condition_function
        self.start_node: Optional[str] = None

    def add_node(self, name: str, func: NodeFunction, is_start: bool = False):
        """Register a function as a node in the graph."""
        self.nodes[name] = func
        if is_start:
            self.start_node = name

    def add_edge(self, from_node: str, to_node: str):
        """Define a linear path: After A, go to B."""
        self.edges[from_node] = to_node

    def add_conditional_edge(self, from_node: str, condition_func: ConditionFunction):
        """
        Define a branching path: After A, let condition_func decide where to go.
        Useful for loops (e.g., if score < 50, go back to start).
        """
        self.conditions[from_node] = condition_func

    async def run(self, initial_state: State) -> Dict[str, Any]:
        """
        Executes the workflow starting from the start_node.
        """
        if not self.start_node:
            raise ValueError("Graph cannot run without a start node.")

        current_node_name = self.start_node
        state = initial_state
        execution_log = []

        # The main execution loop
        while current_node_name:
            execution_log.append(f"Running node: {current_node_name}")
            
            node_func = self.nodes.get(current_node_name)
            if not node_func:
                execution_log.append(f"Error: Node '{current_node_name}' not found.")
                break

            # Execute the node (supports both async and sync functions)
            try:
                if inspect.iscoroutinefunction(node_func):
                    state = await node_func(state)
                else:
                    state = node_func(state)
            except Exception as e:
                execution_log.append(f"Error in node '{current_node_name}': {str(e)}")
                break

            # Determine the next node
            # Priority: 1. Conditional Edge -> 2. Linear Edge -> 3. Stop
            if current_node_name in self.conditions:
                next_node = self.conditions[current_node_name](state)
                current_node_name = next_node
            elif current_node_name in self.edges:
                current_node_name = self.edges[current_node_name]
            else:
                current_node_name = None  # End of the line

        execution_log.append("Workflow completed.")
        return {"final_state": state, "execution_log": execution_log}