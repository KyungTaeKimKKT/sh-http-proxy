from __future__ import annotations
from typing import Optional, TYPE_CHECKING
from datetime import datetime
import json


if TYPE_CHECKING:
    from fastapi import Request

def get_client_ip(request: Request) -> str:
    """ request 객체에서 클라이언트 IP 주소를 추출하는 함수 """
    # FastAPI의 Request 객체에는 Django처럼 request.META가 없기 때문
    x_forwarded_for = request.headers.get("x-forwarded-for")
    if x_forwarded_for:
        # 여러 프록시를 거쳤다면 첫 번째가 실제 클라이언트 IP
        ip = x_forwarded_for.split(",")[0]
    else:
        ip = request.client.host
    return ip


# def print_log(app_name: str="", func_name: str="", msg: dict|str|list|tuple|set|int|float|bool|None ={}) -> None:
#     ts = datetime.now().isoformat()
#     print ( json.dumps({
#         "app_name": app_name,
#         "func_name": func_name,
#         "timestamp": ts,
#         "message": msg
#     }, ensure_ascii=False, indent=4) )

def print_log(**kwargs):
    def default(o):
        try:
            return str(o)
        except Exception:
            return "<unserializable>"
    print(json.dumps(kwargs, ensure_ascii=False, default=default, indent=4))