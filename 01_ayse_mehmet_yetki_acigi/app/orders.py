from app.auth import require_admin


def list_orders(user):
    if not require_admin(user):
        return {'status': 403}
    return ['ord-101', 'ord-102']
