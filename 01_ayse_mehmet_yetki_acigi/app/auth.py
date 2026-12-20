class ForbiddenError(PermissionError):
    pass


def require_admin(user):
    return bool(getattr(user, 'is_admin', False))
