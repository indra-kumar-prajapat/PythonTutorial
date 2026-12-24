# Async endpoints can await non-blocking operations.
import asyncio
from fastapi import FastAPI


app = FastAPI()


@app.get("/")
async def home():
    await asyncio.sleep(3)
    return {
        "message" : "Async api"
    }



# def task():
#     time.sleep(3)
#     return "Done"

# async def task():
#     await asyncio.sleep(3)
#     return 'Done'

