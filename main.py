
from llm_handler import get_tool_call
from executor import execute_tool
from logger import log_execution


def main():
    print("================================")
    print("  OpsFlo AI Tool Calling System")
    print("================================")

    user_message = input("\nEnter your maintenance request: ")

    result = get_tool_call(user_message)

    if result["tool_name"] is None:
        print("\nAI Response:", result["message"])
        return

    tool_name = result["tool_name"]
    arguments = result["arguments"]

    print("\nSelected Tool:", tool_name)
    print("Arguments:", arguments)

    try:
        output = execute_tool(tool_name, arguments)

        print("\nExecution Result:")
        print(output)

        log_execution(
            user_message,
            tool_name,
            arguments,
            output,
            status="success"
        )

        print("\nExecution logged successfully!")

    except Exception as error:
        log_execution(
            user_message,
            tool_name,
            arguments,
            {"error": str(error)},
            status="failed"
        )

        print("\nExecution Error:", error)


if __name__ == "__main__":
    main()
