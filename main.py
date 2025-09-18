import asyncio

async def main():
    try:
        await asyncio.sleep(1)
        print('Hello Async!')
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())