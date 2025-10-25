import os
import logging
from datetime import datetime
from logging.handlers import TimedRotatingFileHandler
from logging.config import dictConfig

LOG_LEVEL = logging.INFO

class ColoredFormatter(logging.Formatter):
    COLORS = {
        'DEBUG': '\033[94m',
        'INFO': '\033[92m',
        'WARNING': '\033[93m',
        'ERROR': '\033[91m',
        'CRITICAL': '\033[91m\033[1m',
        'RESET': '\033[0m'
    }
    
    def format(self, record):
        log_message = super().format(record)
        return f"{self.COLORS.get(record.levelname, '')}{log_message}{self.COLORS['RESET']}"

def setup_logging( module_name:str, logs_dir:str='./logs'):
    if not os.path.exists(logs_dir):
        os.makedirs(logs_dir)
    
    logging_config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'colored': {
                '()': ColoredFormatter,
                'format': '{asctime} {levelname} {name} {message}',
                'style': '{',
            },
        },
        'handlers': {
            'console': {
                'level': LOG_LEVEL,
                'class': 'logging.StreamHandler',
                'formatter': 'colored',
            },
            'file': {
                'level': LOG_LEVEL,
                'class': 'logging.handlers.TimedRotatingFileHandler',
                'filename': os.path.join(logs_dir, f'{module_name}.log'),
                'when': 'midnight',
                'interval': 1,
                'backupCount': 30,
                'formatter': 'colored',
            },
        },
        'loggers': {
            'uvicorn': {
                'handlers': ['console' ], #, 'file'],
                'level': LOG_LEVEL,
                'propagate': False,
            },
            'uvicorn.error': {
                'handlers': ['console' ], #, 'file'],
                'level': LOG_LEVEL,
                'propagate': False,
            },
            'uvicorn.access': {
                'handlers': ['console' ], #, 'file'],
                'level': LOG_LEVEL,
                'propagate': False,
            },
            module_name: {
                'handlers': ['console' ], #, 'file'],
                'level': LOG_LEVEL,
                'propagate': False,
            },
        },
    }
    
    dictConfig(logging_config)

### scheulder_job 로그 정리로 넣을 것
def clean_old_logs(logs_dir, days_to_keep=30):
    """
    지정된 일수보다 오래된 로그 파일을 정리합니다.
    
    Args:
        logs_dir: 로그 디렉토리 경로
        days_to_keep: 유지할 로그 파일의 일수 (기본값: 30)
    """
    import glob
    import time
    from datetime import timedelta
    
    # 현재 시간에서 지정된 일수를 뺀 시간 계산
    cutoff_time = time.time() - (days_to_keep * 24 * 60 * 60)
    
    # 로그 디렉토리의 모든 로그 파일 검색
    log_files = glob.glob(os.path.join(logs_dir, '*.log.*'))
    
    for log_file in log_files:
        # 파일의 수정 시간 확인
        file_mod_time = os.path.getmtime(log_file)
        if file_mod_time < cutoff_time:
            try:
                os.remove(log_file)
                print(f"삭제된 오래된 로그 파일: {log_file}")
            except Exception as e:
                print(f"로그 파일 삭제 중 오류 발생: {e}")

#