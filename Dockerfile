FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
RUN useradd --system --uid 10001 --create-home openstockflow && mkdir /data && chown openstockflow:openstockflow /data
COPY openstockflow /app/openstockflow
USER openstockflow
EXPOSE 8765
VOLUME ["/data"]
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8765/api/v1/health', timeout=3).read()"]
CMD ["python", "-m", "openstockflow", "--container", "--db", "/data/openstockflow.db"]
