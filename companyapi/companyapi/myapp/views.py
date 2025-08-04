from django.shortcuts import render
from rest_framework import viewsets
from .models import Organization, Company, Employee
from .serializers import OrganizationSerializer, CompanySerializer, EmployeeSerializer
from django.http import HttpResponse

# Create your views here.

class OrganizationViewSet(viewsets.ModelViewSet):
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer

class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

def home(request):
    return HttpResponse("""
        <h1>Welcome to the Company API!</h1>
        <p>Visit <a href='/api/'>/api/</a> for the REST API.</p>
    """)
