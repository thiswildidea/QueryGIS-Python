from sanic import Sanic
from sanic.response import empty, json

sanic_json = json

from querygis.common import autodiscover
from querygis.config import host, port, workers
from querygis.config import load_env

# 加载配置文件
load_env()

app = Sanic("sanic-web")

autodiscover(
    app,
    "querygis.controllers",
    recursive=True,
)

app.route("/")(lambda _: empty())
            # 健康检查接口
app.route("/health")
async def health_check(request):
    return sanic_json({"status": "healthy", "service": "PostgreSQL Web Service"})

if __name__ == "__main__":
    app.run(host=host, port=port, workers=workers)
