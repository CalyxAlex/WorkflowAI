from adapters.outlook_adapter import OutlookAdapter

outlook = OutlookAdapter()

def outlook_tools(mcp):
    @mcp.tool()
    def send_email(to: str, subject: str, body: str) -> dict:
        return outlook.send_email(to, subject, body)