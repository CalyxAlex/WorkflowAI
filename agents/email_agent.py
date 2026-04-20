from llama_index.core.agent import FunctionCallingAgent
from llama_index.core.tools import FunctionTool

def send_email_tool(to: str, subject: str, body: str) -> str:
    return f"Email sendt til {to}"

def create_email_agent(llm):
    tools = [FunctionTool.from_defaults(fn=send_email_tool)]
    return FunctionCallingAgent.from_tools(
        tools=tools,
        llm=llm,
        verbose=True
    )