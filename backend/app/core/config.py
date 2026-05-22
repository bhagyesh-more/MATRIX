from pydantic import BaseSettings, Field, AnyUrl

class Settings(BaseSettings):
    database_url: AnyUrl = Field(..., env='DATABASE_URL')
    redis_url: str = Field(..., env='REDIS_URL')
    jwt_secret: str = Field(..., env='JWT_SECRET')
    jwt_refresh_secret: str = Field(..., env='JWT_REFRESH_SECRET')
    access_token_expire_minutes: int = Field(30, env='ACCESS_TOKEN_EXPIRE_MINUTES')
    refresh_token_expire_days: int = Field(7, env='REFRESH_TOKEN_EXPIRE_DAYS')
    cloudinary_cloud_name: str = Field(..., env='CLOUDINARY_CLOUD_NAME')
    cloudinary_api_key: str = Field(..., env='CLOUDINARY_API_KEY')
    cloudinary_api_secret: str = Field(..., env='CLOUDINARY_API_SECRET')
    resend_api_key: str = Field(..., env='RESEND_API_KEY')
    google_oauth_client_id: str = Field(..., env='GOOGLE_OAUTH_CLIENT_ID')
    google_oauth_client_secret: str = Field(..., env='GOOGLE_OAUTH_CLIENT_SECRET')
    github_oauth_client_id: str = Field(..., env='GITHUB_OAUTH_CLIENT_ID')
    github_oauth_client_secret: str = Field(..., env='GITHUB_OAUTH_CLIENT_SECRET')

    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'

settings = Settings()
