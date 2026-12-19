from pydantic import BaseModel, Field
from knowledge_assistant.models import UserContext
from knowledge_assistant.retrieval import KnowledgeBase

class SearchInput(BaseModel):
    query: str = Field(min_length=3, max_length=500)
    top_k: int = Field(default=5, ge=1, le=10)

class FetchInput(BaseModel):
    document_id: str
    version: str
    section_id: str

class VersionInput(BaseModel):
    document_id: str

class DocumentTools:
    def __init__(self, knowledge: KnowledgeBase, user: UserContext):
        self.knowledge, self.user = knowledge, user
    def search_documents(self, query: str, top_k: int = 5) -> list[dict]:
        return [item.model_dump() for item in self.knowledge.search(query, self.user, top_k)]
    def fetch_document_section(self, document_id: str, version: str, section_id: str) -> dict:
        return self.knowledge.fetch_section(document_id, version, section_id, self.user)
    def get_document_version(self, document_id: str) -> list[dict]:
        return [{"document_id": document_id, "version": value}
                for value in self.knowledge.versions(document_id, self.user)]

def as_langchain_tools(document_tools: DocumentTools):
    from langchain_core.tools import StructuredTool
    return [
        StructuredTool.from_function(func=document_tools.search_documents, name="search_documents",
            description="Search enterprise documents the current employee is authorized to read.", args_schema=SearchInput),
        StructuredTool.from_function(func=document_tools.fetch_document_section, name="fetch_document_section",
            description="Fetch a specific section from an authorized document version.", args_schema=FetchInput),
        StructuredTool.from_function(func=document_tools.get_document_version, name="get_document_version",
            description="List only versions of a document the current employee is allowed to read.", args_schema=VersionInput),
    ]
