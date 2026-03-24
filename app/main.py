from fastapi import FastAPI
from . import models
from .database import engine
from .routers import post, user, auth
from .config import settings
from fastapi.middleware.cors import CORSMiddleware

# not neede with alembic as it handles the creation of tables and migrations, this was originally used to create tables in the database with sequel alchemy
# models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]

# To start app : uvicorn app.main:app --reload

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)