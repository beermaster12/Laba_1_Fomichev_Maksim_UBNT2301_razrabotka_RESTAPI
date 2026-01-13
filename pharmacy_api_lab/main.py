from fastapi import FastAPI
from database import engine
import models
from routers import medicines, stats

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API аптеки", version="1.0")

app.include_router(medicines.router)
app.include_router(stats.router)
