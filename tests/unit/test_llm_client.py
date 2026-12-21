import pytest

from agent_engine.core.messages import Message, Role
from agent_engine.llm.schemas import LLMResponse, TokenUssage


class FakeLLMClient:
  async def generate(
      self,
      messages:list[Message]
  )->LLMResponse:
    return LLMResponse(
      message = Message(
        role=Role.ASSISTANT,
        content = "this is a fake LLM respone"
      ),
      finish_reason="token_exhausted",
      usage=TokenUssage(
        input_tokens=10,
        output_tokens=8,
        total_tokens=18,
      )
    )
  @pytest.mark.asyncio
  async def test_fake_llm_client():
    client = FakeLLMClient()

    message =[ Message(
      role = Role.USER,
      content = "hello"
    )]
    response = await client.generate(message)
    assert response.message.role == Role.ASSISTANT
    assert response.message.content == "this is a fake LLM respone"
    assert response.usage.input_tokens == 10
    assert response.usage.output_tokens == 8
    assert response.usage.total_tokens == 18
