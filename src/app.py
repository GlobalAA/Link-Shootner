import uvicorn
from fastapi import FastAPI

from src.routing import register_routers, view_routers

app = FastAPI()


app.include_router(register_routers())
app.include_router(view_routers())

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
