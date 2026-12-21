from google import genai

class GeminiClient:
  def __init__(
      self,
      client:genai.Client,
      model:str
  ):
    ...