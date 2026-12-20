class ForbiddenError(PermissionError):
    pass


def require_admin(user):
    if not getattr(user, 'is_admin', False):
        raise ForbiddenError('403 Admin yetkisi gerekli')
    return True
