from app.auth import require_admin


def load_secret_config(user):
    require_admin(user)
    return {'api_secret': 'prod-super-secret'}
