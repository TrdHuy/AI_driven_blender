FROM python:3.13-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY asset-extractor/requirements.txt /app/requirements.txt
RUN python -m pip install --no-cache-dir --only-binary=:all: -r requirements.txt && python -c "import UnityPy, PIL, texture2ddecoder, etcpak"
COPY asset-extractor/extract.py /app/extract.py
WORKDIR /work
ENTRYPOINT ["python", "/app/extract.py"]
