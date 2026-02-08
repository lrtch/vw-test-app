"""VibeWrapper Test Application - used to validate platform capabilities."""
import logging
import random
from fastapi import FastAPI

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("vw-test-app")

app = FastAPI(title="VW Test App", version="1.0.0")


@app.get("/health")
async def health():
    return {"status": "healthy", "app": "vw-test-app", "version": "1.0.0"}


@app.get("/")
async def root():
    return {"message": "Hello from VW Test App"}


@app.get("/items/{item_id}")
async def get_item(item_id: int):
    logger.info(f"Fetching item {item_id}")
    return {"item_id": item_id, "name": f"Item {item_id}", "price": round(random.uniform(1, 100), 2)}


@app.get("/error")
async def trigger_error():
    """Deliberate error endpoint for testing log analysis."""
    logger.error("Deliberate error triggered for testing")
    raise ValueError("This is a deliberate test error")


@app.get("/slow")
async def slow_endpoint():
    """Simulates a slow response for performance testing."""
    import asyncio
    await asyncio.sleep(2)
    logger.warning("Slow endpoint called - 2s delay")
    return {"status": "slow but ok"}
