# Architecture Documentation

## Data Analytics Service - Architecture Overview

This document describes the architecture, design patterns, and technical decisions for the Data Analytics Service.

## 🏛️ Architecture Pattern

The service follows a **Layered Architecture** pattern with clear separation of concerns:

```
┌─────────────────────────────────────┐
│         FastAPI Application         │
│         (main.py)                   │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│         API Layer (Routes)          │
│    (api/v1/analytics/*.py)          │
│  - Request validation               │
│  - Response formatting              │
│  - Error handling                   │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      Service Layer (Business)       │
│   (services/analytics_service.py)   │
│  - Data processing                  │
│  - Business logic                   │
│  - Pandas/NumPy operations          │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      Core Layer (Infrastructure)    │
│  (core/config.py, database.py)      │
│  - Configuration                    │
│  - Database connections             │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│         MongoDB Database            │
│   (Existing subscription data)      │
└─────────────────────────────────────┘
```

## 📁 Directory Structure

### Layer Responsibilities

#### 1. **API Layer** (`api/v1/analytics/`)
- **Purpose**: HTTP request handling and routing
- **Responsibilities**:
  - Route definitions
  - Query parameter validation
  - HTTP status codes and error responses
  - Response serialization
- **Files**:
  - `spending_summary.py`: Spending summary endpoint
  - `category_breakdown.py`: Category breakdown endpoint
  - `subscription_status.py`: Subscription status endpoint
  - `monthly_trend.py`: Monthly trend endpoint
  - `upcoming_renewals.py`: Upcoming renewals endpoint

#### 2. **Service Layer** (`services/`)
- **Purpose**: Business logic and data processing
- **Responsibilities**:
  - MongoDB queries (via core layer)
  - Data aggregation using Pandas
  - Calculations using NumPy
  - Data transformation
- **Files**:
  - `analytics_service.py`: Main analytics processing service

#### 3. **Models Layer** (`models/`)
- **Purpose**: Data validation and schema definitions
- **Responsibilities**:
  - Pydantic models for request/response validation
  - Type safety
  - API documentation generation
- **Files**:
  - `responses.py`: Response model definitions

#### 4. **Core Layer** (`core/`)
- **Purpose**: Infrastructure and configuration
- **Responsibilities**:
  - Application configuration (environment variables)
  - Database connection management
  - Shared resources
- **Files**:
  - `config.py`: Settings and configuration
  - `database.py`: MongoDB connection handling

#### 5. **Utils Layer** (`utils/`)
- **Purpose**: Reusable helper functions
- **Responsibilities**:
  - Data processing utilities
  - Date formatting
  - Common calculations
- **Files**:
  - `data_processing.py`: Data transformation helpers

## 🔄 Data Flow

### Request Flow

1. **Client Request** → React frontend sends HTTP GET request
2. **FastAPI Router** → Route matches endpoint in `api/v1/analytics/`
3. **Request Validation** → FastAPI validates query parameters using Pydantic
4. **Service Call** → Route handler calls `AnalyticsService` method
5. **Data Fetching** → Service queries MongoDB via Motor (async)
6. **Data Processing** → Service uses Pandas/NumPy for calculations
7. **Response Model** → Data is formatted into Pydantic response model
8. **JSON Response** → FastAPI serializes response to JSON
9. **Client Receives** → React frontend receives JSON for rendering

### Example: Spending Summary Flow

```
Frontend Request
    ↓
GET /api/v1/analytics/spending-summary?user_id=123
    ↓
api/v1/analytics/spending_summary.py
    ↓ (calls)
services/analytics_service.get_spending_summary()
    ↓ (queries)
core/database.py → MongoDB
    ↓ (fetches subscription data)
services/analytics_service.py
    ↓ (processes with Pandas)
DataFrame aggregation by category
    ↓ (returns)
models/responses.SpendingSummaryResponse
    ↓ (serializes)
FastAPI → JSON Response
    ↓
Frontend receives JSON
```

## 🗄️ Database Integration

### MongoDB Connection

- **Driver**: Motor (async MongoDB driver)
- **Connection Management**: Singleton pattern in `core/database.py`
- **Lifecycle**: Connection established on startup, closed on shutdown
- **Configuration**: MongoDB URL and database name from environment variables

### Data Access Pattern

```python
# Service layer accesses database via core layer
database = get_database()
subscriptions = await database.subscriptions.find({"user_id": user_id}).to_list(None)
```

### Expected MongoDB Schema

The service expects the following MongoDB collections (adjust based on your schema):

- **Collection**: `subscriptions`
  - Fields: `user_id`, `name`, `category`, `price`, `status`, `renewal_date`, `created_at`, etc.

## 📊 Data Processing

### Pandas Usage

Pandas is used for:
- **Data Aggregation**: Group by operations (category, month, status)
- **Data Filtering**: Date range filtering, status filtering
- **Data Transformation**: Converting MongoDB documents to DataFrames

### NumPy Usage

NumPy is used for:
- **Mathematical Operations**: Percentage calculations
- **Array Operations**: Efficient numerical computations

### Example Processing Pattern

```python
# 1. Fetch from MongoDB
subscriptions = await self._fetch_user_subscriptions(user_id)

# 2. Convert to DataFrame
df = pd.DataFrame(subscriptions)

# 3. Process with Pandas
category_totals = df.groupby('category')['price'].sum()

# 4. Calculate with NumPy
percentages = (category_totals / category_totals.sum()) * 100

# 5. Format response
return CategoryBreakdownResponse(breakdown=percentages.to_dict())
```

## 🔌 API Design Principles

### Versioning

- **URL Versioning**: `/api/v1/analytics/`
- **Rationale**: Allows breaking changes in future versions without affecting v1
- **Future**: Can add `/api/v2/analytics/` alongside v1

### RESTful Design

- **HTTP Methods**: GET for all endpoints (read-only analytics)
- **Query Parameters**: Used for filtering (user_id, months, days)
- **No Request Body**: All data passed via query parameters (simplifies React integration)

### Response Format

- **Consistent Structure**: All responses use Pydantic models
- **JSON Format**: Ready for direct React consumption
- **Error Handling**: Standardized HTTP status codes

## 🛡️ Error Handling

### Error Flow

1. **Validation Errors**: FastAPI automatically validates query parameters
2. **Service Errors**: Caught in route handlers and converted to HTTP exceptions
3. **Database Errors**: Handled in service layer with appropriate error messages

### Error Response Format

```json
{
  "detail": "Error message description"
}
```

## 🚀 Performance Considerations

### Async Architecture

- **Async I/O**: All database operations use async/await
- **Non-blocking**: FastAPI handles multiple requests concurrently
- **Motor Driver**: Async MongoDB driver prevents blocking

### Optimization Opportunities

1. **Caching**: Add Redis for frequently accessed analytics (future enhancement)
2. **Database Indexing**: Ensure MongoDB indexes on `user_id`, `renewal_date`
3. **Data Aggregation**: Consider MongoDB aggregation pipeline for complex queries
4. **Pagination**: For large datasets, implement pagination (if needed)

## 🔐 Security Considerations

### Current Implementation

- **CORS**: Configured for specific origins
- **Input Validation**: Pydantic validates all inputs
- **No Authentication**: Assumes authentication handled by upstream service/API gateway

### Production Recommendations

1. **Authentication**: Add JWT or API key authentication
2. **Rate Limiting**: Implement rate limiting per user/IP
3. **HTTPS**: Use HTTPS in production
4. **Input Sanitization**: Additional sanitization for user inputs
5. **Database Security**: Use MongoDB authentication and encrypted connections

## 📈 Scalability

### Horizontal Scaling

- **Stateless Design**: Service is stateless (no in-memory state)
- **Load Balancing**: Can run multiple instances behind a load balancer
- **Database Connection Pooling**: Motor handles connection pooling

### Vertical Scaling

- **Async Processing**: Handles high concurrency
- **Efficient Data Processing**: Pandas/NumPy optimized for performance

## 🧪 Testability

### Architecture Benefits

- **Separation of Concerns**: Each layer can be tested independently
- **Dependency Injection**: Service layer can be mocked for unit tests
- **Clear Interfaces**: Pydantic models provide clear contracts

### Testing Strategy

1. **Unit Tests**: Test service layer methods with mocked database
2. **Integration Tests**: Test API endpoints with test database
3. **E2E Tests**: Test full flow from API to database

## 📦 Dependencies

### Core Dependencies

- **FastAPI**: Web framework and API routing
- **Uvicorn**: ASGI server
- **Motor**: Async MongoDB driver
- **Pandas**: Data processing
- **NumPy**: Numerical computations
- **Pydantic**: Data validation

### Dependency Rationale

- **Motor vs PyMongo**: Motor provides async support required for FastAPI
- **Pandas vs Raw Python**: Pandas provides efficient data manipulation
- **Pydantic vs Manual Validation**: Type safety and automatic validation

## 🔄 Future Enhancements

### Potential Additions

1. **Authentication Middleware**: JWT or OAuth integration
2. **Caching Layer**: Redis for frequently accessed data
3. **Background Tasks**: Celery for long-running analytics
4. **GraphQL Support**: Alternative to REST API
5. **Real-time Analytics**: WebSocket support for live updates
6. **Data Export**: CSV/Excel export functionality
7. **Advanced Analytics**: Machine learning predictions

## 🎯 Design Decisions

### Why FastAPI?

- Modern, fast Python web framework
- Automatic API documentation
- Type hints and validation
- Async support out of the box
- Growing industry adoption

### Why Layered Architecture?

- Clear separation of concerns
- Easy to test and maintain
- Scalable and extensible
- Industry standard pattern

### Why Separate Analytics Service?

- **Performance**: Isolated from main backend
- **Scalability**: Can scale independently
- **Maintainability**: Clear ownership of analytics logic
- **Technology Flexibility**: Can use Python data science stack

## 📚 Industry Standards Followed

1. **API Versioning**: URL-based versioning (`/api/v1/`)
2. **Layered Architecture**: Clear separation of concerns
3. **Async Programming**: Non-blocking I/O for performance
4. **Type Safety**: Pydantic models for validation
5. **Configuration Management**: Environment variables
6. **Documentation**: Automatic API docs with FastAPI
7. **Error Handling**: Standardized HTTP error responses
8. **RESTful Design**: Consistent API patterns

---

**Last Updated**: [Current Date]
**Version**: 1.0.0
