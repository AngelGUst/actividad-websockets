## websocket_lib.py
import asyncio
import websockets

async def echo(websocket, path):
    async for message in websocket:
        await websocket.send(message)

def start_server(host='localhost', port=8765):
    return websockets.serve(echo, host, port)
