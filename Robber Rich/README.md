# Robber Rich ERP System

A comprehensive business management system for Robber Rich Chocolate, a premium chocolate manufacturing and retail brand.

## 🏗️ Project Structure

```
Robber Rich/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── core/           # Core configuration
│   │   ├── models/         # Database models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic
│   │   └── utils/          # Utility functions
│   ├── requirements.txt
│   └── main.py
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── hooks/          # Custom hooks
│   │   ├── utils/          # Utility functions
│   │   └── styles/         # Styling
│   ├── package.json
│   └── public/
├── shared/                 # Shared types and utilities
│   ├── types/              # TypeScript types
│   └── constants/          # Shared constants
└── docker-compose.yml      # Development environment
```

## 🚀 Quick Start

### Using Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Robber-Rich
   ```

2. **Copy environment file**
   ```bash
   cp .env.example .env
   ```

3. **Start all services**
   ```bash
   # Development
   docker-compose up -d
   
   # Production
   docker-compose -f docker-compose.prod.yml up -d
   ```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Manual Setup

#### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

#### Frontend Setup
```bash
cd frontend
npm install
npm start
```

## 📋 Features

### Core Modules
- ✅ Manufacturing & Batch Traceability
- ✅ Inventory Management
- ✅ Sales & CRM
- ✅ Accounting & Finance
- ✅ HR & Payroll
- ✅ Analytics Dashboard

### Key Features
- Multi-warehouse inventory management
- Batch and expiry tracking
- Real-time P&L and cash flow
- Role-based access control
- Mobile-responsive PWA
- Light/Dark mode toggle

## 🛠️ Tech Stack

- **Backend**: FastAPI + PostgreSQL
- **Frontend**: React + TailwindCSS
- **Authentication**: JWT + RBAC
- **Deployment**: Self-hosted (LAN/VPS)

## 🔐 Default Login

- **Username**: admin
- **Password**: admin123

## 📊 Database Schema

The system includes comprehensive database models for:
- Users & Authentication
- Products & Categories
- Inventory & Warehouses
- Sales & Customers
- Batches & Production
- HR & Payroll
- Accounting & Finance

## 🚀 Deployment

### Production Setup

1. **Environment Variables**
   ```bash
   # Backend (.env)
   DATABASE_URL=postgresql://user:password@localhost:5432/robber_rich_erp
   SECRET_KEY=your-secret-key-change-in-production
   ALLOWED_ORIGINS=["https://yourdomain.com"]
   
   # Frontend (.env)
   REACT_APP_API_URL=https://api.yourdomain.com
   ```

2. **Database Migration**
   ```bash
   cd backend
   alembic upgrade head
   ```

3. **Build and Deploy**
   ```bash
   # Backend
   docker build -t robber-rich-backend ./backend
   
   # Frontend
   docker build -t robber-rich-frontend ./frontend
   ```

## 📱 API Documentation

The API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📝 License

This project is proprietary software for Robber Rich Chocolate.

## 🤝 Contributing

Please contact the development team for contribution guidelines.

## 📞 Support

For technical support, please contact:
- Email: support@robberrich.com
- Phone: +880-XXX-XXXXXXX