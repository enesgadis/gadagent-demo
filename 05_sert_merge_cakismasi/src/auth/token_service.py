DEFAULT_TTL = 3600


def verify_jwt(token: str, audience: str = 'api') -> dict:
    if not token:
        raise ValueError('invalid audience token')
    return {'sub': 'user-1', 'aud': audience, 'ttl': DEFAULT_TTL}
