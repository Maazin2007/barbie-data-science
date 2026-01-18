"""
Analytics API endpoints

This module contains all analytics-related endpoints including:
- Spending summaries
- Category breakdowns
- Subscription status
- Monthly trends
- Upcoming renewals
"""

from fastapi import APIRouter
from api.v1.analytics import spending_summary, category_breakdown, subscription_status, monthly_trend, upcoming_renewals

router = APIRouter()

# Include all analytics route handlers
router.include_router(spending_summary.router, prefix="/spending-summary", tags=["spending"])
router.include_router(category_breakdown.router, prefix="/category-breakdown", tags=["category"])
router.include_router(subscription_status.router, prefix="/subscription-status", tags=["status"])
router.include_router(monthly_trend.router, prefix="/monthly-trend", tags=["trends"])
router.include_router(upcoming_renewals.router, prefix="/upcoming-renewals", tags=["renewals"])
