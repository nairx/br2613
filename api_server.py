from fastapi import FastAPI

from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/api/products")
def get_products():
    return JSONResponse(
        status_code=200,
        content={"message":"Product List"}
    )