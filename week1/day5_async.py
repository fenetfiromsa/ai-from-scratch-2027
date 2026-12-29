import asyncio
import time
import urllib.request
import json

async def fetch_ai_response(prompt_id: int) -> str:
    print(f"Starting request {prompt_id}")
    await asyncio.sleep(2)
    return f"Response for prompt {prompt_id}"
async def main() -> None:
    start = time.perf_counter()
    results = await asyncio.gather(*(fetch_ai_response(i) for i in range(1, 6)))
    elapsed = time.perf_counter() - start
    print(results)
    print(f"Finished 5 requests in {elapsed:.2f} seconds!")

def get_post(post_id: int) -> dict:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    with urllib.request.urlopen(url, timeout=10) as response:
        raw_data = response.read().decode("utf-8")
        data = json.loads(raw_data)
        return data

post = get_post(1)
print("Post title:", post["title"])


     

asyncio.run(main())


