import asyncio
import websockets

async def handler(websocket):
    async for message in websocket:
        print(f"Mensaje recibido: {message}")

async def main():
    async with websockets.serve(handler, "localhost", 8765):
        await asyncio.Future()  # run forever

if __name__ == '__main__':
    asyncio.run(main())
