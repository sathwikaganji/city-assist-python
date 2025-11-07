from app.api.schemas import PersonalizedAlertRequest, PersonalizedAlertResponse

def run(req: PersonalizedAlertRequest) -> PersonalizedAlertResponse:
    aqi = req.context.aqi
    age = req.profile.age
    flags = set(f.lower() for f in req.profile.medical_flags)
    high_risk = age >= 60 or {"asthma", "copd", "cardiac"} & flags

    if aqi >= 300:
        severity = "severe"
        advice = "Stay indoors; use N95 if outside >10 min."
    elif aqi >= 200:
        severity = "high" if high_risk else "moderate"
        advice = "Limit outdoor activity; prefer public transit."
    elif aqi >= 100:
        severity = "elevated" if high_risk else "normal"
        advice = "Keep outdoor workouts short."
    else:
        severity = "normal"
        advice = "All clear."

    because = f"AQI {aqi} in {req.context.zone}; high-risk={high_risk}"
    return PersonalizedAlertResponse(severity=severity, advice=advice, because=because)
