import os
from dotenv import load_dotenv
import dotenv
from core.utils import print_log

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(BASE_DIR, '.env.dot')

LOCAL_ENV_LOADED = False
if os.path.exists(env_path) and load_dotenv(env_path):
    LOCAL_ENV_LOADED = True
    print("env_path:", env_path)
else:
    LOCAL_ENV_LOADED = False
    print("env_path not found or load failed:", env_path)

def get_env(key, default=None):    
    if not LOCAL_ENV_LOADED:
        return os.environ.get(key, default)
    else:
        return os.environ.get(key, default) or dotenv.get_key(env_path, key)

# from core.setting_log import setup_logging  # setup_logging 함수 임포트
# import traceback, logging
# setup_logging( __name__)
# logger = logging.getLogger(__name__)
import traceback

class Settings:
    TYPE: str = get_env("TYPE", "dev")
    REDIS_HOST:str = get_env("REDIS_HOST", "localhost")
    REDIS_PORT:int = get_env("REDIS_PORT", 6379)
    REDIS_DB_FOR_CACHE:int = int(get_env("REDIS_DB_FOR_CACHE", 1))
    REDIS_DB_FOR_CHANNEL:int = int(get_env("REDIS_DB_FOR_CHANNEL", 0))
    REDIS_PASSWORD:str = get_env("REDIS_PASSWORD", "")

    DRF_API_BASE:str =  get_env("DRF_API_BASE", "http://drf.service.sh")

    print_log(app_name="Settings", func_name="__init__", msg={
        "TYPE": TYPE,
        "DRF_API_BASE": DRF_API_BASE
    })
    
settings = Settings()

