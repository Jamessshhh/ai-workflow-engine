# AI Workflow Engine

A clean, lightweight backend for defining and executing agentic workflows. Built with **FastAPI** and **Python 3**, focusing on structural clarity and state management.

## 🚀 How to Run

1.  **Install Dependencies**
    Ensure you have Python installed, then run:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Start the Server**
    Run the application using Uvicorn:
    ```bash
    uvicorn app.main:app --reload
    ```

3.  **Test the API**
    Open your browser to the automatic documentation:
    * **URL:** `http://127.0.0.1:8000/docs`

    **Quick Test (Code Review Agent):**
    1.  **POST** `/graph/create` with `{"template": "code_review"}` → Copy `graph_id`.
    2.  **POST** `/graph/run` with the `graph_id` and this JSON body to trigger the logic loop:
        ```json
        {
          "initial_state": {
            "code": "def complex():\n    print('Triggering the loop with a very long line of code...')"
          }
        }
        ```

## ⚙️ What the Engine Supports

* **Graph-Based Architecture:** Decouples logic into discrete **Nodes** (functions) connected by **Edges**.
* **State Management:** A strongly-typed shared dictionary (`State`) flows through every node, ensuring data consistency.
* **Conditional Branching & Looping:** Supports dynamic workflows (e.g., `Review -> Refactor -> Review`) using conditional edges based on state values.
* **Async Execution:** The core engine handles asynchronous node execution for high performance.
* **Clean API:** Exposes endpoints to create graphs, run workflows, and inspect state via REST.

## 🔮 Future Improvements

With more time, I would implement:
1.  **Persistence:** Replace in-memory dictionaries with a database (PostgreSQL/SQLite) to persist workflow states and logs.
2.  **Tool Registry:** A dedicated system to register and inject external tools (e.g., Linters, LLM APIs) into nodes dynamically.
3.  **Visualizer:** A frontend interface to render the graph structure and visualize the execution path in real-time.

---