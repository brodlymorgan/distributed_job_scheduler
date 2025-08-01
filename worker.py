import asyncio
import httpx
import random
import sys

WORKER_ID = f"worker-{random.randint(1000,9999)}"
SCHEDULER_URL = "http://localhost:8000"

async def work():
    async with httpx.AsyncClient() as client:
        while True:
            try:
                resp = await client.get(f"{SCHEDULER_URL}/next", params={"worker_id": WORKER_ID})
                job = resp.json()
                print(f"Got job: {job}")
                result = f"Executed: {job['command']} by {WORKER_ID}"
                await asyncio.sleep(random.uniform(1, 3))  # simulate work
                await client.post(f"{SCHEDULER_URL}/report/{job['job_id']}", params={"result": result})
            except httpx.HTTPStatusError as e:
                print("No jobs. Retrying in 5s.")
                await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(work())
