from pydantic import BaseModel, Field
from typing import List, Optional

class Profile(BaseModel):
    age: int
    medical_flags: List[str] = []
    commute_mode: Optional[str] = None

class AQIContext(BaseModel):
    aqi: int
    zone: str

class PersonalizedAlertRequest(BaseModel):
    profile: Profile
    context: AQIContext

class PersonalizedAlertResponse(BaseModel):
    severity: str
    advice: str
    because: str

class RouteRequest(BaseModel):
    source: str
    target: str
    avoid_highways: bool = False
    prefer_bus_lanes: bool = False
    events: List[str] = []

class RouteResponse(BaseModel):
    path: List[str]
    travel_time_min: float
    because: str

class OutageETARequest(BaseModel):
    utility: str
    zone: str

class OutageETAResponse(BaseModel):
    eta_minutes: int
    confidence: float
    because: str

class ImageTriageResponse(BaseModel):
    label: str
    confidence: float
    because: str
