from app.auth import require_admin


def list_orders(user):
    require_admin(user)
    return ['ord-101', 'ord-102']
