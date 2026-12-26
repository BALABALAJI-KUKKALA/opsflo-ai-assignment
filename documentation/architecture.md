# System Architecture

## 1. Overview

The OpsFlo AI Tool Calling System uses an AI model to understand maintenance requests, select an appropriate Python function, validate its arguments, and execute the selected function.

## 2. Architecture Flow

```text
              User
                |
                v
       Streamlit Web Interface
                |
                v
          LLM Handler
                |
                v
          Groq API
       (Tool Selection)
                |
                v
       Selected Tool + Arguments
                |
                v
           Executor
                |
                v
       Pydantic Validation
                |
                v
         Python Functions
                |
        +-------+-------+
        |       |       |
        v       v       v
     Downtime Repair  Summary
     Cost     Cost   Generation
        |       |       |
        +-------+-------+
                |
                v
       Structured Result
                |
                v
       Streamlit / CLI Output

       Logger
          |
          v
   execution_logs.json
```

## 3. Main Components

### User Interface
Streamlit provides a web interface where users enter maintenance requests. A command-line interface is also available.

### LLM Handler
The LLM handler communicates with the Groq API. It analyzes the user's request and selects the appropriate tool with structured arguments.

### Pydantic Schemas
Pydantic validates the arguments before execution. Invalid inputs are rejected.

### Executor
The executor maps the selected tool to its corresponding validation schema and Python function.

### Python Functions
The system provides three functions:
- `calculate_downtime()` – Calculates machine downtime cost.
- `estimate_repair_cost()` – Calculates total repair cost.
- `generate_summary()` – Generates an AI-based maintenance report summary.

### Logger
The logger records execution details, including timestamps, user requests, selected tools, arguments, results, and execution status.

## 4. Execution Workflow

1. The user enters a maintenance request.
2. The LLM analyzes the request.
3. The LLM selects an appropriate tool when required.
4. The application extracts the tool name and arguments.
5. Pydantic validates the arguments.
6. The executor calls the corresponding Python function.
7. The application displays the structured result.
8. The logger records the execution details.

## 5. Error Handling

If the tool name is invalid or the arguments fail validation, the executor rejects the request and reports an error instead of executing the function.

## Conclusion

This modular architecture separates AI-based tool selection, input validation, function execution, and logging. This makes the application easier to understand, test, and maintain.