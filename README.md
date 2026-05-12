# Grievance System

This repository contains a modular grievance management platform with:

- `backend/`: FastAPI backend with JWT auth, PostgreSQL persistence, complaint routing, and ML/NLP hooks.
- `mobile/grievance_mobile/`: Flutter mobile app with offline SQLite storage, a custom sync queue, and dashboard/form flows.
- `infra/`: deployment-oriented assets can be extended here over time.

## Architecture

- Mobile app stores complaints locally in SQLite.
- A custom queue tracks `pending`, `synced`, and `registered` complaint states.
- When connectivity is available, the mobile app syncs queued complaints to FastAPI over REST.
- FastAPI persists system records in PostgreSQL.
- Backend ML services use Hugging Face Transformers, spaCy, and scikit-learn to classify and route complaints.

## Project Structure

```text
.
├── backend
│   ├── app
│   │   ├── api
│   │   ├── core
│   │   ├── models
│   │   ├── schemas
│   │   └── services
│   ├── tests
│   ├── Dockerfile
│   └── requirements.txt
├── mobile
│   └── grievance_mobile
│       ├── lib
│       └── pubspec.yaml
├── infra
├── .env.example
└── docker-compose.yml
```

## Local Run

### Backend

1. Copy `.env.example` to `.env`.
2. Start the backend stack:

```bash
docker compose up --build
```

Backend defaults to `http://localhost:8000`.

Demo user:

- Email: `admin@gov.local`
- Password: `admin123`

### Flutter App

1. Install Flutter SDK locally.
2. Open `mobile/grievance_mobile`.
3. Run:

```bash
flutter create .
flutter pub get
flutter run
```

By default the app points to `http://10.0.2.2:8000` for Android emulators. Update `AppConfig.baseUrl` for physical devices or iOS simulators.

## Extensibility Notes

- Backend services are isolated in `app/services/`.
- API routes are separated in `app/api/routes/`.
- Mobile features are split under `lib/features/`.
- Sync behavior is isolated in `lib/features/sync/`.
- Queue and persistence logic are kept separate from UI for future upgrades.
