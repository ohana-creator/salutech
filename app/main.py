from fastapi import FastAPI

app = FastAPI(
    title="Salutech (PoC, dados sintéticos)",
    version="0.1.0",
)


@app.get("/healthz")
def healthz() -> dict[str, str]:
    # Sonda de vida (liveness): só confirma que o processo responde.
    # Não toca na base de dados; a /readyz fará isso no M1.
    return {"estado": "ok"}
