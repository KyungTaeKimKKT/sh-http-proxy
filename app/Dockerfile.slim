FROM python:3.10-slim
LABEL maintainer="kkt"

ENV PYTHONUNBUFFERED=1 \
    PYTHONPATH="/app:$PYTHONPATH"

# 빌드 및 런타임 의존성 설치
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 작업 디렉토리
WORKDIR /app

# requirements.txt 먼저 복사 후 설치 (캐시 활용)
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# 프로젝트 복사
COPY . .

# uvicorn 기본 실행 명령 (필요시 오버라이드 가능)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "9997"]