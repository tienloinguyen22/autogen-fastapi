import json
from autogen_agentchat.base import TaskResult
from autogen_agentchat.messages import TextMessage
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any, List, Optional
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.responses import FileResponse
from autogen_agentchat.agents import AssistantAgent
from azure.core.credentials import AzureKeyCredential
from autogen_ext.models.azure import AzureAIChatCompletionClient
from autogen_core.models import ModelInfo, ModelFamily
import os
import redis

redis_client = redis.Redis(host='localhost', port=6379, db=0)

app = FastAPI()
app.add_middleware(
  CORSMiddleware,
  allow_origins=["*"],  # Allows all origins
  allow_methods=["*"],  # Allows all methods
  allow_headers=["*"],  # Allows all headers
  allow_credentials=True,
)

# Serve static files
app.mount("/static", StaticFiles(directory="./html"), name="static")

@app.get("/")
async def root():
    """Serve the chat interface HTML file."""
    return FileResponse("./html/app_agent.html")

async def get_agent(session_id: str) -> AssistantAgent:
  # init model & agent
  model_client = AzureAIChatCompletionClient(
    model="openai/gpt-4.1",
    endpoint="https://models.github.ai/inference",
    credential=AzureKeyCredential(os.environ["PERSONAL_GITHUB_TOKEN"]),
    model_info=ModelInfo(
      vision=False,
      function_calling=True,
      json_output=True,
      family=ModelFamily.GPT_4,
      structured_output=False,
    )
  )
  assistant_agent = AssistantAgent(
    name="AssistantAgent",
    model_client=model_client,
    tools=[],
    system_message="You are a helpful assistant.",
    reflect_on_tool_use=True,
    model_client_stream=False
  )

  # load state
  rawState = redis_client.get(f"agent_state:{session_id}")
  if rawState:
    state = json.loads(rawState.decode()) # type: ignore
    await assistant_agent.load_state(state)

  return assistant_agent

async def get_histories():
  result = []
  for key in redis_client.scan_iter("agent_state:*"):
    session_id = key.decode().split(":")[1]
    rawHistory = redis_client.get(f"agent_state:{session_id}")
    if rawHistory:
      history = json.loads(rawHistory.decode())  # type: ignore
      result.append({
        "id": session_id,
        "messages": history['llm_context']['messages']
      })
  return result

@app.get("/histories")
async def histories() -> list[dict[str, Any]]:
  try:
    return await get_histories()
  except Exception as e:
    raise HTTPException(status_code=500, detail=str(e)) from e

@app.post("/chat/{session_id}", response_model=TextMessage)
async def chat(message: TextMessage, session_id: str) -> TextMessage:
  try:
    # generate response
    agent = await get_agent(session_id)
    response = await agent.run(task=message)

    # save state
    state = await agent.save_state()
    redis_client.set(f"agent_state:{session_id}", json.dumps(state))

    # return response
    return response.messages[-1] # type: ignore
  except Exception as e:
    print(e)
    raise HTTPException(status_code=500, detail=str(e)) from e

if __name__ == "__main__":
  import uvicorn
  uvicorn.run(app, host="0.0.0.0", port=8001)
