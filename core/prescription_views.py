from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Prescription, Patient, Doctor


def prescriptions(request):
    if request.method == 'POST':
        Prescription.objects.create(
            patient_id=request.POST.get('patient'),
            doctor_id=request.POST.get('doctor'),
            diagnosis=request.POST.get('diagnosis'),
            medicine_details=request.POST.get('medicine_details'),
            instructions=request.POST.get('instructions'),
            prescription_date=request.POST.get('prescription_date')
        )

        messages.success(request, 'Prescription created successfully!')
        return redirect('prescriptions')

    return render(request, 'core/prescriptions.html', {
        'prescriptions': Prescription.objects.select_related(
            'patient', 'doctor'
        ).all(),
        'patients': Patient.objects.all(),
        'doctors': Doctor.objects.all()
    })


def delete_prescription(request, id):
    prescription = get_object_or_404(Prescription, id=id)

    if request.method == 'POST':
        prescription.delete()
        messages.success(request, 'Prescription deleted successfully!')

    return redirect('prescriptions')