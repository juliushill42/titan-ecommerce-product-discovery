from fastapi import FastAPI
from agent import Agent17
app = FastAPI(title="Ecommerce-Product-Discovery")
agent = Agent17()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
