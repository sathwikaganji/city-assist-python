from fastapi import APIRouter, UploadFile, File
from .schemas import *
from app.services import personalize, routing, outage_eta, image_triage

api = APIRouter(prefix="/v1", tags=["ml"])

@api.post("/alerts/personalize", response_model=PersonalizedAlertResponse)
def personalize_alert(req: PersonalizedAlertRequest):
    return personalize.run(req)

@api.post("/routes/recommend", response_model=RouteResponse)
def recommend_route(req: RouteRequest):
    return routing.run(req)

@api.post("/outage/eta", response_model=OutageETAResponse)
def predict_eta(req: OutageETARequest):
    return outage_eta.run(req)

@api.post("/reports/triage", response_model=ImageTriageResponse)
async def triage(file: UploadFile = File(...)):
    return await image_triage.run(file)
