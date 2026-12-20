from app.secrets_store import load_secret_config


def export_keys(user):
    return load_secret_config(user)
