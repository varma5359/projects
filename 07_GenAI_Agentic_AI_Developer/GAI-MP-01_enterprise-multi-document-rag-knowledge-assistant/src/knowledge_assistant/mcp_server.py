"""Read-only MCP server for authorized enterprise document search and fetch."""
import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from knowledge_assistant.models import UserContext
from knowledge_assistant.retrieval import KnowledgeBase
from knowledge_assistant.tools import DocumentTools

mcp = FastMCP("Meridian Knowledge Tools")

def get_tools():
    user = UserContext(user_id=os.getenv("MCP_USER_ID", "demo-user"),
        department=os.getenv("MCP_USER_DEPARTMENT", "maintenance"),
        groups=os.getenv("MCP_USER_GROUPS", "maintenance").split(","),
        clearance=os.getenv("MCP_USER_CLEARANCE", "internal"))
    return DocumentTools(KnowledgeBase(Path(os.getenv("CHROMA_PATH", "storage/chroma"))), user)

@mcp.tool()
def search_documents(query: str, top_k: int = 5) -> list[dict]:
    """Search only documents visible to the configured MCP service identity."""
    return get_tools().search_documents(query, top_k)

@mcp.tool()
def fetch_document_section(document_id: str, version: str, section_id: str) -> dict:
    """Fetch a section only when the configured MCP identity is authorized."""
    return get_tools().fetch_document_section(document_id, version, section_id)

if __name__ == "__main__":
    mcp.run()
