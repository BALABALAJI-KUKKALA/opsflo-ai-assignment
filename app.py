
import streamlit as st

from llm_handler import get_tool_call
from executor import execute_tool
from logger import log_execution

st.set_page_config(
    page_title="OpsFlo AI Maintenance Assistant",
    page_icon="🛠️",
    layout="centered"
)

st.title("🛠️ OpsFlo AI Maintenance Assistant")

st.write(
    "Enter your maintenance request. "
    "The AI will select the appropriate tool and execute it."
)

user_message = st.text_area(
    "Maintenance Request",
    placeholder="Example: Estimate repair cost with parts cost 5000 rupees and labor cost 3000 rupees."
)

if st.button("Process Request", type="primary"):

    if not user_message.strip():
        st.warning("Please enter a maintenance request.")

    else:
        try:
            with st.spinner("AI is analyzing your request..."):

                result = get_tool_call(user_message)

            if result["tool_name"] is None:

                log_execution(
                    user_message,
                    None,
                    {},
                    {"message": result["message"]},
                    status="no_tool"
                )

                st.info(result["message"])

            else:
                tool_name = result["tool_name"]
                arguments = result["arguments"]

                st.subheader("Selected Tool")
                st.code(tool_name)

                st.subheader("Tool Arguments")
                st.json(arguments)

                try:
                    with st.spinner("Executing tool..."):
                        output = execute_tool(tool_name, arguments)

                    log_execution(
                        user_message,
                        tool_name,
                        arguments,
                        output,
                        status="success"
                    )

                    st.subheader("Execution Result")
                    st.json(output)

                    st.success("Tool executed successfully!")

                except Exception as error:

                    log_execution(
                        user_message,
                        tool_name,
                        arguments,
                        {"error": str(error)},
                        status="failed"
                    )

                    st.error(f"Execution Error: {error}")

        except Exception as error:
            st.error(f"Unable to process request: {error}")
