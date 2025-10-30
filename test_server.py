from aiohttp import web

async def handle(request):
    return web.json_response({"status": "ok"})

app = web.Application()
app.router.add_get("/", handle)

if __name__ == "__main__":
    web.run_app(app, port=8000)

