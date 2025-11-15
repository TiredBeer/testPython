import asyncio

shared = 0
lock = asyncio.Lock()

async def unsafe(task_id, delay=0.001):
    global shared
    async with lock:
        tmp = shared
        await asyncio.sleep(delay)
        shared = tmp + 1
        print(f"Task {task_id} incremented shared to {shared}")

async def main():
    tasks = [asyncio.create_task(unsafe(i)) for i in range(100)]
    await asyncio.gather(*tasks)
    print("Итоговое значение:", shared)

asyncio.run(main())
