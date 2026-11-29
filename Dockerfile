FROM python:3.12-slim

RUN useradd --create-home --uid 1000 appuser
USER appuser
ENV HOME=/home/appuser PATH=/home/appuser/.local/bin:$PATH
WORKDIR /home/appuser/app

COPY --chown=1000:1000 requirements.txt .
RUN python -m pip install --no-cache-dir --user -r requirements.txt

COPY --chown=1000:1000 main.py model.joblib.b64 ./
RUN base64 -d model.joblib.b64 > model.joblib

EXPOSE 7860
CMD ["sh", "-c", "exec python -m uvicorn main:app --host 0.0.0.0 --port ${PORT:-7860}"]
