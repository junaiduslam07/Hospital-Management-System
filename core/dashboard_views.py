
from django.shortcuts import render
from django.utils import timezone

from .models import (
    Doctor,
    Patient,
    Appointment,
    Billing,
    Prescription,
    Medicine,
)


def dashboard(request):
    today = timezone.localdate()

    low_stock_medicines = Medicine.objects.filter(quantity__lte=10)

    expired_medicines = Medicine.objects.filter(
        expiry_date__lt=today
    )

    context = {
        'total_doctors': Doctor.objects.count(),
        'total_patients': Patient.objects.count(),
        'total_appointments': Appointment.objects.count(),
        'total_prescriptions': Prescription.objects.count(),
        'total_bills': Billing.objects.count(),

        'low_stock_medicines': low_stock_medicines,
        'low_stock_count': low_stock_medicines.count(),

        'expired_medicines': expired_medicines,
        'expired_medicine_count': expired_medicines.count(),
    }

    return render(request, 'core/dashboard.html', context)
