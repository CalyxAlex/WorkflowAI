from llama_index.core.agent import FunctionCallingAgent
from llama_index.core.tools import FunctionTool
from agents.email_agent import create_email_agent

def create_main_agent(llm):
    email_agent = create_email_agent(llm)

    def delegate_email(to: str, subject: str, body: str) -> str:
        return email_agent.chat(f"Send email til {to}: {subject} - {body}")

    tools = [FunctionTool.from_defaults(fn=delegate_email)]

    return FunctionCallingAgent.from_tools(
        tools=tools,
        llm=llm,
        verbose=True,
        system_prompt=(
            "Du er en assistent der hjælper med at automatisere "
            "administrative arbejdsgange. Brug dine under-agenter "
            "til at udføre opgaver."
        )
    )