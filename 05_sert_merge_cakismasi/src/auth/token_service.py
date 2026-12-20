DEFAULT_TTL = 3600


def verify_jwt(token: str) -> dict:
    if not token:
        raise ValueError('invalid')
    return {'sub': 'user-1', 'ttl': DEFAULT_TTL}
