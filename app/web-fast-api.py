from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def hello():
    return {"message": "Hello, World!"}

@app.post("/greet")
def greet(name: str = "Guest"):
    return {"message": f"Hello, {name}!"}