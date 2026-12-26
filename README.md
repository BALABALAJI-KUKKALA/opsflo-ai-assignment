
# OpsFlo AI - Structured Tool Calling System

## 1. Project Overview

This project implements an AI-powered maintenance tool calling system using Python and Groq API.

The AI understands user maintenance requests and automatically selects the appropriate Python function. The selected function executes with validated arguments and returns a structured result.

## 2. Technologies Used

- Python
- Groq API
- Pydantic
- Python-dotenv
- JSON

## 3. Features

- AI-based tool selection
- Structured function calling
- Automatic argument extraction
- Input validation using Pydantic
- Safe Python function execution
- Execution logging
- Error handling
- JSON-based log storage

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

Generates a short summary from a maintenance report.

## 5. Project Structure

```text
opsflo-ai-assignment/
│
├── logs/
│   └── execution_logs.json
│
├── main.py
├── functions.py
├── schemas.py
├── llm_handler.py
├── executor.py
├── logger.py
├── test_executor.py
├── test_functions.py
├── test_schemas.py
├── test_tool_calling.py
├── requirements.txt
├── README.md
└── .env
```

## 6. Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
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

## 10. Execution Logging

Every successful or failed tool execution is recorded in:

```text
logs/execution_logs.json
```

The log contains:

- Timestamp
- Tool name
- Arguments
- Execution result
- Execution status

## 11. Error Handling

The system validates tool arguments using Pydantic.

It rejects:

- Negative downtime hours
- Negative repair costs
- Missing required arguments
- Unknown tool names

## 12. Security

- API keys are stored in environment variables.
- Tool arguments are validated before execution.
- Only predefined Python functions can be executed.
- The system does not execute AI-generated Python code.
