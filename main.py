from fastapi import FastAPI
from routes import create_user, get_all_user, get_user_by_user_id
from db import engine, Base

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)

app.include_router(create_user.router)
app.include_router(get_all_user.router)
app.include_router(get_user_by_user_id.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}
