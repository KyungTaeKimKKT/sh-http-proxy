import redis.asyncio as redis
from fastapi import Response, Request, requests
from fastapi.responses import JSONResponse
from core.config import settings
import json, pickle, httpx

import traceback
import core.utils as utils
from core.utils import print_log

app_name = __name__

try:
    redis_client = redis.Redis(
                host=settings.REDIS_HOST, 
                port=settings.REDIS_PORT, 
                db=settings.REDIS_DB_FOR_CACHE, 
                password= settings.REDIS_PASSWORD, 
                decode_responses=False  # 변경: 데이터를 바이너리로 가져오기 위해 False로 설정
                )
except Exception as e:
    print_log(app_name=app_name, func_name="get_redis_client", msg={
        " redis client creation error": str(e)
    })

NO_PROXY_PATHS = ["/api/users/connection-to-no-auth/"]

async def get_cache(key: str, drf_path: str, request: Request):
    try:
        if drf_path in NO_PROXY_PATHS:
            return await handle_no_proxy_path(drf_path, request)


        value = await redis_client.get(key)
        if value is None:
            async with httpx.AsyncClient() as client:
                response = await client.get( settings.DRF_API_BASE + drf_path)
                response.raise_for_status()
                value = response.content
                await redis_client.set(key, value)
                return Response(content=value, media_type=response.headers.get("Content-Type"))
        else:
            return Response(content=value, media_type=response.headers.get("Content-Type"))
    except Exception as e:
        print_log(app_name=app_name, func_name="get_cache", msg={
            "Error": str(e),
            "traceback": traceback.format_exc()
        })
        return Response( status_code=500, content={"error": str(e)})


async def handle_no_proxy_path(drf_path: str, request: Request):
    print_log(app_name=app_name, func_name="handle_no_proxy_path", msg={
        "drf_path": drf_path
    })
    match drf_path:
        case "/api/users/connection-to-no-auth/":
            client_ip = utils.get_client_ip(request)
            return JSONResponse(
                    content={'status': 'success', 'client_ip': client_ip},
                    media_type='application/json'
                )
        case _:
            return Response( status_code=500, content={"error": f"Invalid path: {drf_path}"})

# async def get_cache(key: str, drf_path: str, request: Request):
#     retry = False
#     try:
#         print_log(app_name=app_name, func_name="get_cache", msg={
#             "key": key,
#             "drf_path": drf_path
#         })
#         # headers = {
#         #     k: v for k, v in request.headers.items()
#         #     if k.lower() in ["authorization", "accept", "user-agent"]
#         # }   # FastAPI Request headers → dict로 변환
#         headers = {
#             "Authorization": request.headers.get("authorization"),
#             "Accept": request.headers.get("accept"),
#             "User-Agent": request.headers.get("user-agent"),
#         }
#         print_log(app_name=app_name, func_name="get_cache", msg={
#             "headers": headers
#         })
#         value = await redis_client.get(key)    

#         if 'resources/login-logo' in drf_path :
#             if value is None :
#                 async with httpx.AsyncClient() as client:
#                     response = await client.get( settings.DRF_API_BASE + drf_path)
#                     if response.status_code == 200:
#                         value = await redis_client.get(key)                        
#                         return Response(content=pickle.loads(value), media_type="image/jpeg")
#                     else:
#                         return None
#             else:
#                 return Response(content=pickle.loads(value), media_type="image/jpeg")

#         elif 'api/users/connection-to-no-auth/' in drf_path:
#             client_ip = utils.get_client_ip(request)
#             print_log(app_name=app_name, func_name="get_cache", msg={
#                 "client_ip": client_ip
#             })
#             return JSONResponse(
#                     content={'status': 'success', 'client_ip': client_ip},
#                     media_type='application/json'
#                 )


#         print_log(app_name=app_name, func_name="get_cache", msg={
#             "value": value,
#             "type": type(value)
#         })
#         if value is None :
#             async with httpx.AsyncClient() as client:
#                 response = await client.get( settings.DRF_API_BASE + drf_path, headers=headers)
#                 print_log(app_name=app_name, func_name="get_cache", msg={
#                     "response": response.status_code
#                 })
#                 if response.status_code == 200:
#                     # return Response(content=response.content, media_type=response.headers.get("Content-Type"))
#                     value = await redis_client.get(key)   
#                     _json = pickle.loads(value)
#                     return _json
#                 else:
#                     return None
#         else:
#             _json = pickle.loads(value)
#             print_log(app_name=app_name, func_name="get_cache", msg={
#                 "Normal Cache": _json,
#                 "type": type(_json)
#             })
#             return _json

#     except Exception as e:
#         print_log(app_name=app_name, func_name="get_cache", msg={
#             "Error": str(e),
#             "traceback": traceback.format_exc()
#         })
#         logger.error(f"traceback: {traceback.format_exc()}")
#         return None

async def set_cache(key: str, value: str, expire: int = 600):
    return await redis_client.set(key, value, expire)
