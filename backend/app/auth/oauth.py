from fastapi import HTTPException

OAUTH_PROVIDERS = {
    'google': {
        'authorize_url': 'https://accounts.google.com/o/oauth2/auth',
        'token_url': 'https://oauth2.googleapis.com/token'
    },
    'github': {
        'authorize_url': 'https://github.com/login/oauth/authorize',
        'token_url': 'https://github.com/login/oauth/access_token'
    }
}


def build_authorization_url(provider: str, client_id: str, redirect_uri: str, scope: str) -> str:
    if provider not in OAUTH_PROVIDERS:
        raise HTTPException(status_code=400, detail='Unsupported OAuth provider')
    config = OAUTH_PROVIDERS[provider]
    return f"{config['authorize_url']}?client_id={client_id}&redirect_uri={redirect_uri}&response_type=code&scope={scope}"
