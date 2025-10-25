from fastapi import Request
from urllib.parse import urlparse, urlencode

# import logging, traceback
# logger = logging.getLogger(__name__)

from core.utils import print_log

app_name = __name__

def create_cache_key(request: Request) -> str:
    url = urlparse(request.url)
    path = url.path
    query_params = dict( request.query_params )
    print_log(app_name=app_name, func_name="create_cache_key", msg={
        "request": request,
        "url": url,
        "path": path,
        "query_params": query_params
    })
    if query_params:
        query_str = urlencode(sorted(query_params.items()))
        return f"{path}?{query_str}"
    return path
