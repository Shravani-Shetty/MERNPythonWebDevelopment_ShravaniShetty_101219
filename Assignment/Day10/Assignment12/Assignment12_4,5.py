
print("Assignment 12 - Q4 and Q5")

from fastapi import FastAPI
import time
import asyncio

app = FastAPI()

# Q4 - Synchronous API
@app.get("/courses/sync")
def get_courses_sync():
    print("Q4: Request Started")
    time.sleep(3)

    print("Q4: Request Completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }


# Q5 - Asynchronous API
@app.get("/courses/async")
async def get_courses_async():
    print("Q5: Request Started")
    await asyncio.sleep(3)

    print("Q5: Request Completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }
