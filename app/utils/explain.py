def because(*reasons: str) -> str:
    return " | ".join([r for r in reasons if r])
