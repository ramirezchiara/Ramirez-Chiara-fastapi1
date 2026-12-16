import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

modello = joblib.load("modello_appartamenti.joblib")

class Colpo(BaseModel):
    parola: str

class Appartamento(BaseModel):
    superficie_mq: float
    distanza_centro_km: float
    piano: int

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.get("/canone")
def pagina_canone():
    return FileResponse("static/canone.html")

@app.get("/ping")
def ping():
    return {"risposta": "pong"}

@app.get("/gioca")
def gioca(parola: str):
    if parola == "ping":
        return {"risposta": "pong"}
    return {"risposta": "Non ho capito: scrivi ping"}

@app.post("/gioca")
def gioca_post(colpo: Colpo):
    if colpo.parola == "ping":
        return {"risposta": "pong"}
    return {"risposta": "Non ho capito: scrivi ping"}

@app.post("/previsione")
def previsione(appartamento: Appartamento):
    dati = pd.DataFrame([appartamento.model_dump()])
    canone = modello.predict(dati)[0]
    return {"canone_mensile": round(float(canone))}