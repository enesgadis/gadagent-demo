from src.auth.token_service import verify_jwt


def standard_checkout(token: str, total: float) -> dict:
    claims = verify_jwt(token)
    return {'user': claims['sub'], 'total': total}


def express_checkout(token: str, total: float) -> dict:
    claims = verify_jwt(token)
    return {'express': True, 'user': claims['sub'], 'total': total}
