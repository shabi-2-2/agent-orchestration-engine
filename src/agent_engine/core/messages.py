from enum import Enum

from pydantic import BaseModel


class Role(Enum):
  SYSTEM="system"
  USER="user"
  ASSISTANT = "assistant"
  TOOL = "tool"

class Message(BaseModel):
  role:Role
  content:str
  name:str|None=None
  tool_call_id:str|None=None