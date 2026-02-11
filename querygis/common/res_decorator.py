"""Response decorators"""

from functools import wraps
from sanic.response import json


def async_json_resp(func):
    """Async JSON response decorator"""
    @wraps(func)
    async def wrapper(request, *args, **kwargs):
        try:
            result = await func(request, *args, **kwargs)
            return json(result)
        except Exception as e:
            return json({"error": str(e)}, status=500)
    return wrapper
