from mcp.server.fastmcp import FastMCP
from tools.outlook_tool import outlook_tools
from dotenv import load_dotenv

load_dotenv()

# environmental variables
SERVER_NAME = "WorkflowAI"

# initializes server
mcp = FastMCP(SERVER_NAME)

# tools
outlook_tools(mcp)

def main():
    mcp.run(transport="stdio") # stdio for local test, sse for several users later

if __name__ == "__main__":
    main()


