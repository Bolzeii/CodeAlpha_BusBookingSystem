from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Cloud-Based Bus Pass System is running!"}