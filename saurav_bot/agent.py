from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import  LiteLlm
from google.genai import types
# 3rd import is mainly used for to configure the model parameters and other settings for the agent.

root_agent = LiteLlm(
    # IN THE  place of the model parameter, you can use any of the following models: such as openai , anthropic, cohere, google, etc.
    model='gemini-3.5-flash', 
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    generation_config=types.GenerationConfig(temperature=0.7, max_output_tokens=512)
)

