# AI Social Media Assistant Bot

A local-first private Telegram SaaS bot for generating optimized social media posts with Gemini and resizing uploaded images for target platforms.

## Features

- Private login for admin-created users
- Telegram dashboard, profile memory, history, and admin panel
- Gemini-powered content generation and revision
- Pillow image processing with aspect-ratio preserving smart center crop
- FastAPI health and basic user/admin endpoints
- PostgreSQL, SQLAlchemy, Alembic, Redis, Celery
- Docker and Docker Compose deployment

## 1. Create Telegram Bot With BotFather

Open Telegram and message `@BotFather`.

Run `/newbot`, follow the prompts, and copy the bot token into `.env` as `TELEGRAM_BOT_TOKEN`.

## 2. Get Telegram Numeric Admin ID

Message `@userinfobot` on Telegram. Copy your numeric ID into `.env` as `ADMIN_IDS`.

For multiple admins, use comma-separated IDs:

```env
ADMIN_IDS=123456789,987654321
```

## 3. Get Gemini API Key

Create an API key in Google AI Studio, then set:

```env
GEMINI_API_KEY=your_key_here
```

## 4. Create `.env`

Copy the example file:

```powershell
Copy-Item .env.example .env
```

For local Windows runs without Docker, use localhost service URLs:

```env
DATABASE_URL=postgresql+asyncpg://socialbot:socialbot_password@localhost:5432/socialbot
REDIS_URL=redis://localhost:6379/0
```

## 5. Run Locally Without Docker

Install Python 3.12, PostgreSQL, and Redis. Create a PostgreSQL database/user matching your `.env`.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
python -m app.main
```

Run the API in another terminal:

```powershell
.venv\Scripts\activate
uvicorn app.api.main:app --reload --port 8000
```

Health check:

```powershell
Invoke-WebRequest http://127.0.0.1:8000/health
```

## 6. Run With Docker Compose

```powershell
docker compose up --build
```

The bot, API, worker, PostgreSQL, Redis, and migration service start together.

## 7. Create The First Admin

Admins are Telegram IDs listed in `ADMIN_IDS`. No database admin account is required for the Telegram admin panel.

After the bot starts, send `/admin` from an admin Telegram account and choose `Create User`.

## 8. Run Database Migrations

Local:

```powershell
alembic upgrade head
```

Docker:

```powershell
docker compose run --rm migrate
```

## 9. Start The Bot

```powershell
python -m app.main
```

Then open Telegram and send `/start` to the bot.

## 10. Test The Complete Flow

1. Set `ADMIN_IDS` to your numeric Telegram ID.
2. Start the bot.
3. Send `/admin`.
4. Create a user with username, password, full name, and duration.
5. Send `/start` from the user account.
6. Log in with the created credentials.
7. Complete the brand profile.
8. Choose `Generate Content`.
9. Select platform, language, goal, and persona.
10. Send text and wait for Gemini output.
11. Try a revision button.
12. Upload an image and verify resized outputs.
13. Open `History` to see saved generations.

## Voice Transcription

The voice pipeline downloads Telegram voice files and calls `app.services.voice_service.transcribe_voice`.

For the MVP, that function raises `VoiceTranscriptionNotConfigured` with a clear message. The adapter is ready for OpenAI Whisper API or local Whisper integration.

## API

- `GET /health`
- `GET /users/{username}`
- `GET /users/{user_id}/history`
- `GET /admin/stats`
- `GET /admin/users`
- `POST /admin/users`

Telegram remains the main interface.
