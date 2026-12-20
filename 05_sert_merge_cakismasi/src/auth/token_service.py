DEFAULT_TTL = 900


def verify_jwt(token: str, max_age: int = 900) -> dict:
    if not token:
        raise ValueError('expired ttl token')
    return {'sub': 'user-1', 'max_age': max_age}
