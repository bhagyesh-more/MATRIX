from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
import logging

logger = logging.getLogger('matrix_api')
logging.basicConfig(level=logging.INFO)

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        logger.info('Request: %s %s', request.method, request.url)
        response: Response = await call_next(request)
        logger.info('Response: %s %s', response.status_code, request.url)
        return response
