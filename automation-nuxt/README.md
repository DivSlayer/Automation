# Automation Nuxt Frontend

Frontend application for the Automation system built with Nuxt 3.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Set the API base URL (optional, defaults to http://localhost:8000):
```bash
export API_BASE_URL=http://localhost:8000
```

Or create a `.env` file:
```
API_BASE_URL=http://localhost:8000
```

3. Start the development server:
```bash
npm run dev
```

The app will be available at http://localhost:3000

## Features

- User authentication (login, register, password change)
- Dashboard with attendance tracking
- Message system (inbox, outbox, send)
- Leave request management
- Personnel management (staff only)
- RTL support for Persian language
- Responsive design with Tailwind CSS

## Backend API

Make sure the Django backend is running on http://localhost:8000 with CORS enabled.
