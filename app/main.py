from fastapi import FastAPI

app = FastAPI(
    title="wather organization Data Server",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Server is running"
    }