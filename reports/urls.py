from django.urls import path
# from .views import CreateReportAPIView,ReportListAPIView,ReportDetailAPIView
from .views import *






urlpatterns = [
    path("create/",CreateReportAPIView.as_view(),name="create-report"),
    path("",ReportListAPIView.as_view(),name="report-list"),
    path("<int:pk>/",ReportDetailAPIView.as_view(),name="report-detail"),
    path("orders/",orders_api),
    path("customers/",customers_api),
    path("payments/",payments_api),
    path("inventory/",inventory_api),
    path("async-report/",async_report),

]


