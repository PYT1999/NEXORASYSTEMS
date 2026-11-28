from pathlib import Path
from aiohttp import web
from server import PromptServer

@PromptServer.instance.routes.get("/filmstudio/")
async def filmstudio(request):
    return web.FileResponse(Path(__file__).with_name("Studio.html"))

NODE_CLASS_MAPPINGS = {}
