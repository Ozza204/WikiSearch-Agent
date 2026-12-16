from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper, DuckDuckGoSearchAPIWrapper
from langchain_core.tools import Tool
from datetime import datetime

from ddgs.exceptions import DDGSException
from langchain_core.tools import ToolException


class SafeDuckDuckGoSearchRun(DuckDuckGoSearchRun):
    def _run(self, query: str) -> str:
        try:
            return super()._run(query)
        except DDGSException as error:
            raise ToolException(
                "Web search returned no usable results. "
                "Tell the user the search failed and leave sources empty."
            ) from error

# create a search tool
search_tool = SafeDuckDuckGoSearchRun(
    name="search",
    description="Search the web for information",
    api_wrapper=DuckDuckGoSearchAPIWrapper(region="us-en", backend="duckduckgo"),   
    handle_tool_error=True,
)