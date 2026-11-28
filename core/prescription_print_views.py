from django.shortcuts import render, get_object_or_404
from .models import Prescription


def print_prescription(request, id):
    prescription = get_object_or_404(
        Prescription.objects.select_related('patient', 'doctor'),
        id=id
    )

    return render(
        request,
        'core/print_prescription.html',
        {'prescription': prescription}
    )
