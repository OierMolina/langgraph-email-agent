from typing import Literal, TypedDict

from pydantic import BaseModel, Field


Priority = Literal["alta", "media", "baja"]


class EmailExample(BaseModel):
    id: str
    subject: str
    body: str
    sender: str
    received_at: str
    should_create_task: bool
    proposed_task_title: str | None = None
    proposed_task_description: str | None = None
    priority: Priority | None = None


class TaskProposal(BaseModel):
    requires_task: bool = Field(description="Whether the email requires a task.")
    task_title: str | None = Field(default=None, description="Short actionable task title.")
    task_description: str | None = Field(default=None, description="Task details and deadline if present.")
    priority: Priority | None = Field(default=None, description="Task priority based on urgency.")
    reason: str = Field(description="Short explanation for the decision.")


class EmailAgentState(TypedDict, total=False):
    subject: str
    body: str
    sender: str
    received_at: str
    requires_task: bool
    task_title: str | None
    task_description: str | None
    priority: Priority | None
    reason: str

