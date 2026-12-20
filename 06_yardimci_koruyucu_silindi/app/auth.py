def require_admin(user):
    if not getattr(user, 'is_admin', False):
        raise PermissionError('403 Admin gerekli')
