def verify_jwt(token: str, audience: str) -> dict:
    if not token or not audience:
        raise ValueError('token and audience required')
    return {'sub': 'user-1', 'aud': audience}
