import cloudinary
import cloudinary.uploader
from app.core.config import settings

cloudinary.config(
    cloud_name=settings.cloudinary_cloud_name,
    api_key=settings.cloudinary_api_key,
    api_secret=settings.cloudinary_api_secret,
    secure=True
)


def upload_asset(file_path: str, folder: str | None = None) -> dict:
    payload = {'file': file_path, 'resource_type': 'auto'}
    if folder:
        payload['folder'] = folder
    return cloudinary.uploader.upload(**payload)
