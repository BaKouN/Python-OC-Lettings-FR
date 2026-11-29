# Build stage: compile the dependencies into wheels.
FROM python:3.13-slim AS builder

WORKDIR /build
COPY requirements.txt .
RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt


# Runtime stage: only the wheels, the code and the collected static files.
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

RUN useradd --create-home app
WORKDIR /app

COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir /wheels/* && rm -rf /wheels

COPY --chown=app:app . .

# collectstatic only reads files; the throwaway key never reaches the running container.
RUN SECRET_KEY=collectstatic-only python manage.py collectstatic --noinput

# SQLite writes its journal next to the database file, so the folder must be writable.
RUN chown app:app /app

USER app
EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate --noinput && python manage.py set_admin_password && exec gunicorn oc_lettings_site.wsgi --bind 0.0.0.0:${PORT} --workers 2 --access-logfile -"]
