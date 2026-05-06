from fastapi import FastAPI

from src.interfaces.api.routes import router

app = FastAPI(title="modules, bounded context and task generation test")
app.include_router(router)
