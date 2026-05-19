"""Security and authentication utilities"""

from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def verify_api_key(api_key: str = Depends(api_key_header)):
    """Verify API key (placeholder for now)"""
    # TODO: Implement actual API key verification
    if api_key is None:
        # Allow requests without API key for development
        return None
    return api_key
