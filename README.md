# OpsFlo AI – Structured Tool Calling System

## 1. Project Overview

OpsFlo AI is an AI-powered maintenance assistant built using Python, Groq API, and Streamlit.

The system understands maintenance-related user requests and automatically selects the appropriate Python function using AI-based structured tool calling.

It extracts the required arguments, validates them using Pydantic, executes the selected function, and returns structured results.

The application also generates AI-powered maintenance report summaries and maintains execution logs.

## 2. Technologies Used

- Python
- Groq API
- Streamlit
- Pydantic
- Python-dotenv
- JSON

## 3. Features

- AI-based tool selection
- Structured function calling
- Automatic argument extraction
- Input validation using Pydantic
- Safe Python function execution
- AI-powered maintenance report summarization
- Execution logging
- Error handling
- JSON-based log storage
- Streamlit web interface
- Cloud deployment using Render

## 4. Available Tools

### Calculate Downtime

Calculates the total machine downtime cost.

Formula:

Total Cost = Hours × Cost Per Hour

Example:

5 hours × ₹2000 = ₹10000

### Estimate Repair Cost

Calculates the total repair cost.

Formula:

Total Repair Cost = Parts Cost + Labor Cost

Example:

₹5000 + ₹3000 = ₹8000

### Generate Summary

Uses the Groq API to generate a short, meaningful summary of a maintenance report.

The summary identifies:
- Problem
- Action taken
- Current status

## 5. Project Structure

```text
opsflo-ai-assignment/
│
├── logs/
│   └── execution_logs.json
│
├── app.py
├── main.py
├── functions.py
├── schemas.py
├── llm_handler.py
├── executor.py
├── logger.py
├── test.py
├── test_executor.py
├── test_functions.py
├── test_schemas.py
├── test_tool_calling.py
├── requirements.txt
├── README.md
└── .gitignore
```

The `.env` file is created locally and is not uploaded to GitHub.

## 6. Installation

Clone the repository:

```bash
git clone https://github.com/BALABALAJI-KUKKALA/opsflo-ai-assignment.git
```

Open the project folder:

```bash
cd opsflo-ai-assignment
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 7. Environment Configuration

Create a `.env` file in the project root folder.

Add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

## 8. Run the Application

### Streamlit Web Application

```bash
streamlit run app.py
```

### Command-Line Application

```bash
python main.py
```

Example input:

```text
Estimate repair cost with parts cost 5000 rupees and labor cost 3000 rupees.
```

Expected result:

```text
Selected Tool: estimate_repair_cost

Execution Result:
{
    'parts_cost': 5000.0,
    'labor_cost': 3000.0,
    'total_repair_cost': 8000.0
}
```

## 9. Run Tests

```bash
python test_functions.py
python test_schemas.py
python test_executor.py
python test_tool_calling.py
```

These tests verify function execution, input validation, error handling, and AI-based tool selection.

## 10. Execution Logging

Tool execution details are recorded in:

```text
logs/execution_logs.json
```

Each log entry contains:

- Timestamp
- Original user request
- Selected tool name
- Tool arguments
- Execution result
- Execution status

Both successful and failed tool executions are recorded.

## 11. Error Handling and Validation

The system validates tool arguments using Pydantic.

It rejects:

- Negative downtime hours
- Negative repair costs
- Missing required arguments
- Invalid input values
- Unknown tool names

## 12. Security

- API keys are stored in environment variables.
- Tool arguments are validated before execution.
- Only predefined Python functions can be executed.
- The system does not execute AI-generated Python code.

## 13. Deployment

The Streamlit application is deployed using Render.

**Live Application:**

https://opsflo-ai-assignment.onrender.com

**GitHub Repository:**

https://github.com/BALABALAJI-KUKKALA/opsflo-ai-assignment

## Documentation and Sample Outputs

### Sample Inputs and Outputs
The `outputs/` folder contains example maintenance requests and their expected results.

- `outputs/sample_inputs.json`
- `outputs/sample_outputs.json`

### Project Documentation
The `documentation/` folder contains additional project details.

- `documentation/assumptions.md` – Project assumptions and requirements.
- `documentation/tradeoffs.md` – Technology choices and their trade-offs.
- `documentation/production_improvements.md` – Possible improvements for production use.
- `documentation/architecture.md` – System architecture and execution workflow.

These documents explain the design decisions, system workflow, limitations, and future improvements.