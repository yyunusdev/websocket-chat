import asyncio
from websockets.asyncio.server import serve


async def echo(websocket):
    async for message in websocket:
        print(f"Gelen: {message}")
        await websocket.send(message)


async def main():
    async with serve(echo, "localhost", 8765) as server:
        print("Sunucu çalışıyor: ws://localhost:8765")
        await server.serve_forever()


asyncio.run(main())