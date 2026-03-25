from typing import Literal

from pydantic import BaseModel


class EmailExample(BaseModel):
    id: str
    subject: str
    body: str
    sender: str
    received_at: str
    should_create_task: bool
    proposed_task_title: str | None = None
    proposed_task_description: str | None = None
    priority: Literal["alta", "media", "baja"] | None = None

