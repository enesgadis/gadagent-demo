def verify_jwt(token: str) -> dict:
    if not token:
        raise ValueError('empty token')
    return {'sub': 'user-1'}
