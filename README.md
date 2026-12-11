# StockFlow – Inventory & Warehouse Management System

StockFlow is a web-based inventory and warehouse management application developed with Vue.js, FastAPI, and PostgreSQL.

## Features

- Dashboard and analytics
- Product and category management
- Warehouse and stock management
- Stock movement tracking
- Order management
- User management
- JWT authentication and session management
- Role-based access control
- Company settings
- Reports and charts

## Technologies

**Frontend**

- Vue.js 3
- JavaScript
- Pinia
- Vite
- Bootstrap

**Backend**

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- JWT Authentication

## Project Structure

    StockFlow/
    ├── backend/
    │   ├── app/
    │   │   ├── routers/
    │   │   ├── main.py
    │   │   ├── models.py
    │   │   ├── schemas.py
    │   │   └── security.py
    │   └── requirements.txt
    ├── src/
    ├── public/
    ├── package.json
    └── README.md

### Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file inside the backend directory and configure your own database connection and secret key.

Start the backend:

```bash
python -m uvicorn app.main:app --reload --port 8001
```

### Frontend

Open a new terminal in the project root:

```bash
npm install
npm run dev
```

### API Documentation

After starting the backend, visit:

http://127.0.0.1:8001/docs

## Project Status

Under development.

## Credits

The frontend is based on the ArchitectUI Vue 3 dashboard template by DashboardPack. Original template attribution and license notices are retained. Third-party components remain subject to their respective licenses.

## 📸 Proje Ekran Görüntüleri

![StockFlow 1](screenshots/Ekran%20Resmi%202026-12-11%2019.41.49.png)
![StockFlow 2](screenshots/Ekran%20Resmi%202026-12-11%2019.41.54.png)
![StockFlow 3](screenshots/Ekran%20Resmi%202026-12-11%2019.42.07.png)
![StockFlow 4](screenshots/Ekran%20Resmi%202026-12-11%2019.42.18.png)
![StockFlow 5](screenshots/Ekran%20Resmi%202026-12-11%2019.42.26.png)
![StockFlow 6](screenshots/Ekran%20Resmi%202026-12-11%2019.42.35.png)
![StockFlow 7](screenshots/Ekran%20Resmi%202026-12-11%2019.42.42.png)
![StockFlow 8](screenshots/Ekran%20Resmi%202026-12-11%2019.42.50.png)
