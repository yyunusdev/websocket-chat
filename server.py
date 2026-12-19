import asyncio
from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

connected = set()


async def handler(websocket):
    connected.add(websocket)
    print(f"Yeni bağlantı. Toplam: {len(connected)}")
    try:
        async for message in websocket:
            print(f"Gelen: {message}")
            for client in list(connected):
                try:
                    await client.send(message)
                except ConnectionClosed:
                    pass
    finally:
        connected.remove(websocket)
        print(f"Bağlantı koptu. Toplam: {len(connected)}")


async def main():
    async with serve(handler, "localhost", 8765) as server:
        print("Sunucu çalışıyor: ws://localhost:8765")
        await server.serve_forever()


asyncio.run(main())