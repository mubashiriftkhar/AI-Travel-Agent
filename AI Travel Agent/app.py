from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from orchestrator import orchstrator
from SummarizeTravel import results
import time
import json
import asyncio

# import your orchstrator here
# from orchestrator import orchstrator

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

async def orch_stream_wrapper(state):
    """
    This wraps your orchestrator and the results() async generator.
    It executes orchestrator first to get tool outputs,
    then calls your results(state) which streams the LLM summary tokens.
    """
    # Step 1: Run orchestration (tool gathering, reasoning, etc.)
    orch = orchstrator()
    output = orch.execute(state=state)

    # Step 2: Stream summarization from your results() async generator
    async for chunk in results(output):
        if hasattr(chunk, "content") and chunk.content:
            # LLM returns structured message chunks; yield text only
            yield chunk.content
        elif isinstance(chunk, str):
            yield chunk
        # small safety delay (optional)
        await asyncio.sleep(0.01)


@app.post("/plan")
async def plan(request: Request):
    body = await request.json()

    async def event_stream():
        start = time.time()
        # Stream from orchestrator + summarizer
        async for token in orch_stream_wrapper(body):
            yield token
        yield "\n"  # signal completion
        print(f"Completed stream in {time.time()-start:.2f}s")

    return StreamingResponse(event_stream(), media_type="text/plain")