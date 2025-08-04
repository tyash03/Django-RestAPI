from rest_framework import serializers
from .models import Organization, Company, Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['id', 'name', 'position', 'company']

class CompanySerializer(serializers.ModelSerializer):
    employees = EmployeeSerializer(many=True, read_only=True)
    class Meta:
        model = Company
        fields = ['id', 'name', 'organization', 'employees']

class OrganizationSerializer(serializers.ModelSerializer):
    companies = CompanySerializer(many=True, read_only=True)
    class Meta:
        model = Organization
        fields = ['id', 'name', 'companies']
