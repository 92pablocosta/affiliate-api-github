from fastapi import FastAPI


app = FastAPI(
    title="API de afiliados / Affiliate API"
)

@app.get("/health")
def check_health():
    return {
        "status": "OK"
    }

