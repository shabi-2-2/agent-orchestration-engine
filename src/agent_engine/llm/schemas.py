from pydantic import BaseModel

from agent_engine.core.messages import Message


class TokenUssage(BaseModel):
  input_tokens:int
  output_tokens:int
  total_tokens:int

class LLMResponse(BaseModel):
  message:Message
  finish_reason:str|None=None
  usage:TokenUssage|None=None