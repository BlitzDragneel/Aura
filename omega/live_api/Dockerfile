# OMEGA Live API on Railway (built from the repository root). Only what the service reads is copied.
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 && rm -rf /var/lib/apt/lists/*
WORKDIR /srv
COPY omega/live_api/requirements.txt omega/live_api/requirements.txt
RUN pip install --no-cache-dir -r omega/live_api/requirements.txt
COPY omega/live_api omega/live_api
COPY omega/academy omega/academy
COPY edges edges
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 MALLOC_ARENA_MAX=2 OMEGA_API_HOST=:: OMEGA_API_PORT=8787 OMEGA_LOW_MEMORY=1 OMEGA_API_LOCKED_START=1 OMEGA_LOOK=1 OMEGA_SITE=http://omega.railway.internal:3000 OMEGA_FX_RECORD= FORWARDED_ALLOW_IPS=*
RUN useradd -r omega
USER omega
WORKDIR /srv/omega/live_api
CMD ["python", "-m", "omega_live"]
