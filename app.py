from fastapi import FastAPI
from controllers.chat_controller import chat_router


app = FastAPI()
app.include_router(chat_router)

@app.get("/")
def index():
    return {"message": "Welcome to the AI Sales Agent API!"}