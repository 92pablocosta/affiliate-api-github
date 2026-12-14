from fastapi import FastAPI


app = FastAPI(
    title="API de Afiliados / Affiliate API"
)


@app.get("/health")
def check_helath():
    return {
        "status": "OK"
    }

