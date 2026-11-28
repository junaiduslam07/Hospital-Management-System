
from django.contrib import admin
from django.utils import timezone

from .models import (
    Doctor,
    Patient,
    Appointment,
    Treatment,
    Medicine,
    Billing,
    MedicalHistory,
    Prescription,
)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'specialization', 'phone', 'email')
    search_fields = ('name', 'specialization', 'phone', 'email')
    list_per_page = 20


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'gender', 'blood_group', 'phone')
    search_fields = ('name', 'phone', 'address')
    list_filter = ('gender', 'blood_group')
    list_per_page = 20


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'patient', 'doctor',
        'appointment_date', 'appointment_time', 'status'
    )
    search_fields = ('patient__name', 'doctor__name')
    list_filter = ('status', 'appointment_date')
    list_per_page = 20


@admin.register(Treatment)
class TreatmentAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'patient', 'doctor',
        'diagnosis', 'treatment_date'
    )
    search_fields = ('patient__name', 'doctor__name', 'diagnosis')
    list_filter = ('treatment_date',)
    list_per_page = 20


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'company',
        'quantity',
        'price',
        'expiry_date',
        'stock_status',
        'expiry_status',
    )

    search_fields = ('name', 'company')
    list_filter = ('expiry_date',)
    list_per_page = 20

    @admin.display(description='Stock Status')
    def stock_status(self, obj):
        if obj.quantity <= 10:
            return 'LOW STOCK - Refill Required'
        return 'In Stock'

    @admin.display(description='Expiry Status')
    def expiry_status(self, obj):
        if obj.expiry_date < timezone.localdate():
            return 'EXPIRED'
        return 'Valid'


@admin.register(Billing)
class BillingAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'patient', 'description',
        'total_amount', 'paid_amount',
        'due_amount', 'payment_status', 'bill_date'
    )
    search_fields = ('patient__name', 'description')
    list_filter = ('payment_status', 'bill_date')
    list_per_page = 20


@admin.register(MedicalHistory)
class MedicalHistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'record_date')
    search_fields = (
        'patient__name', 'allergies', 'chronic_diseases'
    )
    list_filter = ('record_date',)
    list_per_page = 20


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'patient', 'doctor',
        'diagnosis', 'prescription_date'
    )
    search_fields = ('patient__name', 'doctor__name', 'diagnosis')
    list_filter = ('prescription_date',)
    list_per_page = 20
