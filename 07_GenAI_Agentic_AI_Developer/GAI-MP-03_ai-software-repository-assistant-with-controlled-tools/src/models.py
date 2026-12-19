from typing import Literal
from pydantic import BaseModel, Field

TaskType = Literal["explain", "search", "dependencies", "tests", "patch"]

class TaskRequest(BaseModel):
    repository: str = Field(default="local", min_length=1, max_length=100)
    task: str = Field(min_length=5, max_length=2000)

class TaskPlan(BaseModel):
    task_type: TaskType
    query: str = Field(min_length=1, max_length=500)
    path_glob: str | None = None
    test_target: str | None = None

class CodeMatch(BaseModel):
    path: str
    line: int
    text: str

class FileExcerpt(BaseModel):
    path: str
    start_line: int
    end_line: int
    content: str
    repository_sha: str

class TestSummary(BaseModel):
    target: str
    passed: bool
    exit_code: int
    output: str
    timed_out: bool = False

class PatchProposal(BaseModel):
    title: str
    task: str
    diff: str
    base_sha: str
    files: list[str]
    requires_approval: bool = True

class PatchValidation(BaseModel):
    valid: bool
    base_sha: str
    issues: list[str] = Field(default_factory=list)
