from fastapi import APIRouter, HTTPException, Request
from core.config import settings
import core.cache_service as CacheService
from urllib.parse import quote, unquote

router = APIRouter()

# PREFIX = "/fastapi/"
import traceback
from core.utils import print_log

app_name = __name__

def get_redis_key(full_path:str, query_string:str) -> str:
    # 반드시 DRF/FastAPI 모두 같은 코드 써야 함
    redis_key = unquote(full_path).replace('/', ':').strip(':')
    redis_key =f":{settings.REDIS_DB_FOR_CACHE}:{redis_key}:{query_string}"
    return  redis_key


@router.get(f"{{path:path}}")
async def cached_proxy(path: str, request: Request):
    try:
        full_path = request.url.path                      # path only
        full_url = str(request.url)                       # full URL
        query_string = request.url.query                  # only query string

        redis_key = get_redis_key(full_path, query_string)
        if query_string:
            drf_url = full_path +'?' + query_string
        else:
            drf_url = full_path
 
        print_log(app_name=app_name, func_name="cached_proxy", msg={
            "full_path": full_path,
            "full_url": full_url,
            "query_string": query_string,
            "drf_url": drf_url,
            "redis_key": redis_key
        })
        return await CacheService.get_cache(redis_key, drf_url, request)
    except Exception as e:
        print_log(app_name=app_name, func_name="cached_proxy", msg={
            "Error": str(e),
            "traceback": traceback.format_exc()
        })
        return {"error": str(e)}

