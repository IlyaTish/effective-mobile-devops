FROM python:3.14-slim

LABEL description="Effective Mobile test backend service"

RUN useradd --create-home --system --shell /bin/bash appuser

WORKDIR /home/appuser

COPY app.py .

RUN chown -R appuser:appuser /home/appuser && \
    chmod 500 app.py

USER appuser

EXPOSE 8080

CMD ["python", "app.py"]