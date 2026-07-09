from fastapi import FastAPI
from dotenv import load_dotenv
from .routers import employee, files, queries
from .lifespan import lifespan
 
load_dotenv()

app = FastAPI(lifespan=lifespan)

app.include_router(employee.router)
app.include_router(files.router)
app.include_router(queries.router)
