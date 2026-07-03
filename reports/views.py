from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import (CreateReportSerializer,ReportSerializer,)
from .services import ReportService
from django.shortcuts import get_object_or_404
from .models import Report
import time
import asyncio
from .async_services import fetch_all_data
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny




class CreateReportAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = CreateReportSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        report = ReportService.create_report(request.user,serializer.validated_data)
        response = ReportSerializer(report)
        return Response(response.data,status=status.HTTP_201_CREATED)

    
    
class ReportListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        reports = ReportService.get_reports(request.user)
        serializer = ReportSerializer(reports,many=True)
        return Response(serializer.data)  
    
class ReportDetailAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        report = get_object_or_404(
            Report,
            id=pk,
            user=request.user
        )

        serializer = ReportSerializer(report)

        return Response(serializer.data)      


@api_view(["GET"])
@permission_classes([AllowAny])
def orders_api(request):

    time.sleep(2)

    return Response({

        "orders":120,

        "sales":50000

    })

@api_view(["GET"])
@permission_classes([AllowAny])
def customers_api(request):

    time.sleep(2)

    return Response({

        "customers":80

    })
    
    
@api_view(["GET"])
@permission_classes([AllowAny])
def payments_api(request):

    time.sleep(2)

    return Response({

        "payments":45000

    })
    
@api_view(["GET"])
@permission_classes([AllowAny])
def inventory_api(request):

    time.sleep(2)

    return Response({

        "products":350

    })  
    
@api_view(["GET"])
@permission_classes([AllowAny])
def async_report(request):

    start = time.time()

    data = asyncio.run(fetch_all_data())

    end = time.time()

    return Response({

        "execution_time":round(end-start,2),

        "data":data

    })      
