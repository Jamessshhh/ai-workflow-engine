import uuid
from typing import Dict, Any, List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .engine import WorkflowEngine
from .workflow import create_code_review_graph

# --- Pydantic Models (Input Validation) ---
class CreateGraphRequest(BaseModel):
    template: str = "code_review"  # Simple way to select our example workflow

class RunGraphRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]

# --- In-Memory Storage ---
# In a real app, this would be a database (SQLite/Postgres)
graphs: Dict[str, WorkflowEngine] = {}
runs: Dict[str, Dict[str, Any]] = {}

app = FastAPI(title="AI Workflow Engine Assignment")

@app.post("/graph/create")
async def create_graph(request: CreateGraphRequest):
    """
    Endpoint to instantiate a new workflow graph.
    Required by assignment .
    """
    graph_id = str(uuid.uuid4())
    
    if request.template == "code_review":
        # Load the specific "Option A" workflow we built
        graph = create_code_review_graph()
        graphs[graph_id] = graph
        return {"graph_id": graph_id, "message": "Code Review Agent graph created."}
    
    raise HTTPException(status_code=400, detail="Unknown template. Try 'code_review'.")

@app.post("/graph/run")
async def run_graph(request: RunGraphRequest):
    """
    Endpoint to execute a graph.
    Required by assignment .
    """
    graph_id = request.graph_id
    if graph_id not in graphs:
        raise HTTPException(status_code=404, detail="Graph not found")
    
    engine = graphs[graph_id]
    
    # Execute the workflow
    # This runs our engine.py logic
    result = await engine.run(request.initial_state)
    
    # Store result so we can retrieve it later
    run_id = str(uuid.uuid4())
    runs[run_id] = result
    
    return {
        "run_id": run_id,
        "final_state": result["final_state"],
        "execution_log": result["execution_log"]
    }

@app.get("/graph/state/{run_id}")
async def get_run_state(run_id: str):
    """
    Endpoint to get the state of a run.
    Required by assignment .
    """
    if run_id not in runs:
        raise HTTPException(status_code=404, detail="Run ID not found")
    
    return runs[run_id]

@app.get("/")
async def root():
    return {"message": "AI Workflow Engine is running. Go to /docs to test."}