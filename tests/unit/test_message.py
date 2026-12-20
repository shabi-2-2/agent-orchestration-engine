import pytest
from pydantic import ValidationError

from agent_engine.core.messages import Message, Role


def test_create_user_message():
  message = Message(
    role=Role.USER,
    content = "hello agent"
  )
  assert message.role==Role.USER
  assert message.content =="hello agent"
  assert message.name==None
  assert message.tool_call_id==None

def test_create_system_message():
  message=Message(
    role=Role.SYSTEM,
    content = "you are a helpful agent"
  )
  assert message.role==Role.SYSTEM

def test_invalid_role():
  with pytest.raises(ValidationError):
    Message(
      role="Invalid_role",
      content="Hello"
    )
def test_missing_content():
  with pytest.raises(ValidationError):
    Message(
      role=Role.USER
    )
def test_message_serialization():
  message=Message(
    role=Role.USER,
    content="hello"
  )
  data = message.model_dump(mode="json")
  assert data=={
    "role":"user",
    "content":"hello",
    "name":None,
    "tool_call_id":None
  }
def test_message_deserialization():
  data={
    "role":"assistant",
    "content":"hello there"
  }
  message = Message.model_validate(data)
  assert message.role ==Role.ASSISTANT
  assert message.content=="hello there"