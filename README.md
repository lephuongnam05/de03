# de03 - Users app (Flask + PostgreSQL)

## Chạy local
    pip install -r requirements.txt
    python app.py
Mở http://localhost:5000 (không có DATABASE_URL thì dùng SQLite).

## Chạy bằng Docker
    docker compose up -d
Mở http://localhost:8080

## Deploy
Push lên `main` -> GitHub Actions:
- `deploy.yml`: gọi Deploy Hook để Render deploy (secret RENDER_DEPLOY_HOOK_URL).
- `docker.yml`: build và push image lên ghcr.io/lephuongnam05/de03.
