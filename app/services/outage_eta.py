import pandas as pd
import numpy as np
from app.api.schemas import OutageETARequest, OutageETAResponse
from pathlib import Path

HIST = Path("data/outages/history.csv")

def _baseline_minutes(utility:str, zone:str)->int:
    if not HIST.exists():
        return 90  # default
    df = pd.read_csv(HIST)
    filt = (df.utility==utility) & (df.zone==zone)
    if df[filt].empty:
        return int(df["minutes"].mean())
    return int(df[filt]["minutes"].rolling(10, min_periods=1).mean().iloc[-1])

def run(req: OutageETARequest) -> OutageETAResponse:
    eta = _baseline_minutes(req.utility, req.zone)
    conf = 0.6
    because = f"Rolling baseline from recent {req.utility} outages in {req.zone}"
    return OutageETAResponse(eta_minutes=eta, confidence=conf, because=because)
