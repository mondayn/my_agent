#### at cmd line, my agent folder
#### > adk run my_agent


from google.adk.agents.llm_agent import Agent

import warnings
warnings.filterwarnings("ignore", category=UserWarning)

model='gemini-2.5-flash'
# model='gemini-2.5-pro'



#### returns 10:30 for any city
#### return 5pm if 'other' is used

def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    return {"status": "success", "city": city, "time": "10:30 AM"}

def get_other_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    return {"status": "success", "city": city, "time": "05:00 PM"}

params = {'name':'root_agent','tools':[get_current_time,get_other_time]}


#### returns great search results

from google.adk.tools import google_search  
params = {'name':'root_agent','tools':[google_search]}


#### accurately answers 'how many branches are at https://github.com/pandas-dev/pandas'

from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPServerParams

token = '....'
gh_tool = McpToolset(
            connection_params=StreamableHTTPServerParams(
                url="https://api.githubcopilot.com/mcp/",
                headers={
                    "Authorization": f"Bearer {token}",
                    "X-MCP-Toolsets": "all",
                    "X-MCP-Readonly": "true"
                },
            ),
        )

params = {'name':'root_agent','tools':[gh_tool]}


############# required

root_agent = Agent(**params)