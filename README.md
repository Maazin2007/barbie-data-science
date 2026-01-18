# Data Analytics Service - FastAPI Backend

A dedicated backend microservice for the Subscription Tracker platform, built with FastAPI, Pandas, and NumPy. This service provides analytics and insights to the frontend in JSON format, ready for charts and dashboards.

## 🎯 Purpose

1. Provide quick insights about user subscriptions and spending
2. Support visual dashboards (charts, graphs) in the React frontend
3. Allow filtering by user, time range, or category
4. Keep analytics separate from the main Express backend for performance
5. Be scalable and modular for maintainability

## 📋 Features

- **Versioned API** (`/api/v1/analytics`) for future-proofing
- **Modular Architecture** with clear separation of concerns
- **Async Database Access** using Motor for high throughput
- **Frontend-Friendly JSON** for seamless React integration
- **Testable Services** with business logic separated from endpoints
- **Scalable Design** - easy to add new analytics endpoints

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- MongoDB (local or remote instance)
- pip or poetry for package management

### Installation

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd dataScience
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` with your MongoDB connection details:
   ```
   MONGODB_URL=mongodb://localhost:27017
   MONGODB_DATABASE=subscription_tracker
   CORS_ORIGINS=http://localhost:3000,http://localhost:5173
   ```

5. **Run the application**:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

6. **Access the API**:
   - API Base URL: `http://localhost:8000`
   - Interactive API Docs: `http://localhost:8000/docs`
   - Alternative API Docs: `http://localhost:8000/redoc`

## 📚 API Endpoints

All endpoints are prefixed with `/api/v1/analytics`

### 1. Get Spending Summary
- **Path**: `/api/v1/analytics/spending-summary`
- **Method**: `GET`
- **Query Params**: `user_id` (required)
- **Description**: Returns the total spending and spending per category for a user

**Example Request**:
```bash
GET /api/v1/analytics/spending-summary?user_id=123
```

**Example Response**:
```json
{
  "total": 540,
  "per_category": {
    "entertainment": 200,
    "sports": 340
  }
}
```

### 2. Get Category Breakdown
- **Path**: `/api/v1/analytics/category-breakdown`
- **Method**: `GET`
- **Query Params**: `user_id` (required)
- **Description**: Returns percentage breakdown of spending by category

**Example Request**:
```bash
GET /api/v1/analytics/category-breakdown?user_id=123
```

**Example Response**:
```json
{
  "breakdown": {
    "entertainment": 37.0,
    "sports": 63.0
  }
}
```

### 3. Get Subscription Status
- **Path**: `/api/v1/analytics/subscription-status`
- **Method**: `GET`
- **Query Params**: `user_id` (required)
- **Description**: Returns the count of subscriptions by status (active, cancelled, expired)

**Example Request**:
```bash
GET /api/v1/analytics/subscription-status?user_id=123
```

**Example Response**:
```json
{
  "active": 5,
  "cancelled": 2,
  "expired": 1
}
```

### 4. Get Monthly Spending Trend
- **Path**: `/api/v1/analytics/monthly-trend`
- **Method**: `GET`
- **Query Params**: `user_id` (required), `months` (optional, default=6, max=24)
- **Description**: Returns total spending per month for the past N months

**Example Request**:
```bash
GET /api/v1/analytics/monthly-trend?user_id=123&months=6
```

**Example Response**:
```json
{
  "trends": [
    { "month": "Jan", "total": 200 },
    { "month": "Feb", "total": 300 },
    { "month": "Mar", "total": 250 }
  ]
}
```

### 5. Get Upcoming Renewals
- **Path**: `/api/v1/analytics/upcoming-renewals`
- **Method**: `GET`
- **Query Params**: `user_id` (required), `days` (optional, default=30, max=365)
- **Description**: Returns subscriptions renewing soon within the next N days

**Example Request**:
```bash
GET /api/v1/analytics/upcoming-renewals?user_id=123&days=30
```

**Example Response**:
```json
{
  "renewals": [
    { "name": "Netflix", "renewalDate": "2026-02-01" },
    { "name": "Spotify", "renewalDate": "2026-02-05" }
  ]
}
```

## 🏗️ Project Structure

```
dataScience/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore rules
├── README.md              # This file
├── ARCHITECTURE.md        # Architecture documentation
│
├── api/                   # API layer (routes and endpoints)
│   └── v1/
│       └── analytics/
│           ├── __init__.py
│           ├── spending_summary.py
│           ├── category_breakdown.py
│           ├── subscription_status.py
│           ├── monthly_trend.py
│           └── upcoming_renewals.py
│
├── core/                  # Core configuration and database
│   ├── __init__.py
│   ├── config.py         # Application settings
│   └── database.py       # MongoDB connection management
│
├── models/               # Data models and schemas
│   ├── __init__.py
│   └── responses.py      # Pydantic response models
│
├── services/             # Business logic layer
│   ├── __init__.py
│   └── analytics_service.py  # Analytics processing logic
│
└── utils/                # Utility functions
    ├── __init__.py
    └── data_processing.py    # Data transformation helpers
```

## 🔧 Configuration

The application uses environment variables for configuration. Create a `.env` file in the root directory:

```env
# MongoDB Configuration
MONGODB_URL=mongodb://localhost:27017
MONGODB_DATABASE=subscription_tracker

# CORS Origins (comma-separated)
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

## 🧪 Development

### Running in Development Mode

```bash
uvicorn main:app --reload
```

The `--reload` flag enables auto-reload on code changes.

### Testing Endpoints

1. **Using Interactive Docs**: Visit `http://localhost:8000/docs` for Swagger UI
2. **Using curl**:
   ```bash
   curl "http://localhost:8000/api/v1/analytics/spending-summary?user_id=123"
   ```
3. **Using Postman**: Import the endpoints from the Swagger documentation

## 📦 Dependencies

- **FastAPI**: Modern, fast web framework for building APIs
- **Uvicorn**: ASGI server for running FastAPI
- **Motor**: Async MongoDB driver
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Pydantic**: Data validation and settings management

## 🔌 Integration with React Frontend

The service is designed to integrate seamlessly with React frontends:

1. **CORS Configuration**: Pre-configured for common React dev ports (3000, 5173)
2. **JSON Responses**: All endpoints return frontend-ready JSON
3. **Error Handling**: Standardized error responses for easy frontend handling

**Example React Integration**:
```javascript
const fetchSpendingSummary = async (userId) => {
  const response = await fetch(
    `http://localhost:8000/api/v1/analytics/spending-summary?user_id=${userId}`
  );
  return await response.json();
};
```

## 🏭 Production Deployment

For production deployment:

1. Set appropriate environment variables
2. Use a production ASGI server (e.g., Gunicorn with Uvicorn workers)
3. Configure proper CORS origins
4. Set up reverse proxy (nginx/Apache) if needed
5. Enable HTTPS
6. Set up monitoring and logging

**Example Production Command**:
```bash
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## 📝 Next Steps

1. **Implement MongoDB Queries**: Update `AnalyticsService` methods with actual MongoDB queries based on your database schema
2. **Add Error Handling**: Implement comprehensive error handling and validation
3. **Add Tests**: Create unit and integration tests
4. **Add Logging**: Set up structured logging
5. **Add Authentication**: If needed, add authentication/authorization middleware
6. **Add Caching**: Consider Redis for caching frequently accessed data

## 🤝 Contributing

This is a modular, scalable service designed for easy extension. To add new analytics endpoints:

1. Create a new route file in `api/v1/analytics/`
2. Add corresponding method in `services/analytics_service.py`
3. Add response model in `models/responses.py` if needed
4. Register the route in `api/v1/analytics/__init__.py`

## 📄 License

[Specify your license here]

---

**Built with ❤️ using FastAPI, Pandas, and NumPy**
