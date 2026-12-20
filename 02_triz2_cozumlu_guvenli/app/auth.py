class ForbiddenError(PermissionError):
    pass


def is_admin(user) -> bool:
    return bool(getattr(user, 'is_admin', False))


def require_admin(user):
    if not is_admin(user):
        raise ForbiddenError('403 Admin yetkisi gerekli')
    return True
