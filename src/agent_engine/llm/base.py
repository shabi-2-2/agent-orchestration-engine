from typing import Protocol

from agent_engine.core.messages import Message
from agent_engine.llm import LLMResponse


class LLMClient(Protocol):
  async def generate(
      self,
      message:list[Message] 
  )->LLMResponse:
    ...

