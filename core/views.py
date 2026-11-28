
from decimal import Decimal, InvalidOperation

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.db.models import Q
from django.utils import timezone

from .models import (
    Doctor, Patient, Appointment,
    Treatment, Medicine, Billing, MedicalHistory
)


def dashboard(request):
    return render(request, 'core/dashboard.html')


# LOGIN AND LOGOUT

def user_login(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Invalid username or password!')

    return render(request, 'core/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')


# DOCTORS

def doctors(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')

        if Doctor.objects.filter(phone=phone).exists():
            messages.error(request, 'Phone number already exists!')
        else:
            Doctor.objects.create(
                name=request.POST.get('name'),
                specialization=request.POST.get('specialization'),
                phone=phone,
                email=request.POST.get('email')
            )
            messages.success(request, 'Doctor added successfully!')

        return redirect('doctors')

    return render(request, 'core/doctors.html', {
        'doctors': Doctor.objects.all()
    })


def edit_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)

    if request.method == 'POST':
        phone = request.POST.get('phone')

        if Doctor.objects.filter(phone=phone).exclude(id=id).exists():
            messages.error(request, 'Phone number already exists!')
        else:
            doctor.name = request.POST.get('name')
            doctor.specialization = request.POST.get('specialization')
            doctor.phone = phone
            doctor.email = request.POST.get('email')
            doctor.save()
            messages.success(request, 'Doctor updated!')
            return redirect('doctors')

    return render(request, 'core/edit_doctor.html', {'doctor': doctor})


def delete_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)

    if request.method == 'POST':
        doctor.delete()
        messages.success(request, 'Doctor deleted!')

    return redirect('doctors')


# PATIENTS

def patients(request):
    if request.method == 'POST':
        Patient.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            gender=request.POST.get('gender'),
            blood_group=request.POST.get('blood_group', ''),
            phone=request.POST.get('phone'),
            address=request.POST.get('address')
        )
        messages.success(request, 'Patient added successfully!')
        return redirect('patients')

    return render(request, 'core/patients.html', {
        'patients': Patient.objects.all()
    })


def edit_patient(request, id):
    patient = get_object_or_404(Patient, id=id)

    if request.method == 'POST':
        patient.name = request.POST.get('name')
        patient.age = request.POST.get('age')
        patient.gender = request.POST.get('gender')
        patient.blood_group = request.POST.get('blood_group', '')
        patient.phone = request.POST.get('phone')
        patient.address = request.POST.get('address')
        patient.save()

        messages.success(request, 'Patient updated!')
        return redirect('patients')

    return render(request, 'core/edit_patient.html', {'patient': patient})


def delete_patient(request, id):
    patient = get_object_or_404(Patient, id=id)

    if request.method == 'POST':
        patient.delete()
        messages.success(request, 'Patient deleted!')

    return redirect('patients')


# APPOINTMENTS

def appointments(request):
    if request.method == 'POST':
        Appointment.objects.create(
            patient_id=request.POST.get('patient'),
            doctor_id=request.POST.get('doctor'),
            appointment_date=request.POST.get('appointment_date'),
            appointment_time=request.POST.get('appointment_time'),
            status=request.POST.get('status') or 'Pending'
        )
        messages.success(request, 'Appointment added successfully!')
        return redirect('appointments')

    return render(request, 'core/appointments.html', {
        'appointments': Appointment.objects.select_related('patient', 'doctor').all(),
        'patients': Patient.objects.all(),
        'doctors': Doctor.objects.all()
    })


def edit_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id)

    if request.method == 'POST':
        appointment.patient_id = request.POST.get('patient')
        appointment.doctor_id = request.POST.get('doctor')
        appointment.appointment_date = request.POST.get('appointment_date')
        appointment.appointment_time = request.POST.get('appointment_time')
        appointment.status = request.POST.get('status')
        appointment.save()

        messages.success(request, 'Appointment updated!')
        return redirect('appointments')

    return render(request, 'core/edit_appointment.html', {
        'appointment': appointment,
        'patients': Patient.objects.all(),
        'doctors': Doctor.objects.all()
    })


def delete_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id)

    if request.method == 'POST':
        appointment.delete()
        messages.success(request, 'Appointment deleted!')

    return redirect('appointments')


# TREATMENTS

def treatments(request):
    if request.method == 'POST':
        Treatment.objects.create(
            patient_id=request.POST.get('patient'),
            doctor_id=request.POST.get('doctor'),
            diagnosis=request.POST.get('diagnosis'),
            description=request.POST.get('description'),
            treatment_date=request.POST.get('treatment_date')
        )
        messages.success(request, 'Treatment added successfully!')
        return redirect('treatments')

    return render(request, 'core/treatments.html', {
        'treatments': Treatment.objects.select_related('patient', 'doctor').all(),
        'patients': Patient.objects.all(),
        'doctors': Doctor.objects.all()
    })


def edit_treatment(request, id):
    treatment = get_object_or_404(Treatment, id=id)

    if request.method == 'POST':
        treatment.patient_id = request.POST.get('patient')
        treatment.doctor_id = request.POST.get('doctor')
        treatment.diagnosis = request.POST.get('diagnosis')
        treatment.description = request.POST.get('description')
        treatment.treatment_date = request.POST.get('treatment_date')
        treatment.save()

        messages.success(request, 'Treatment updated!')
        return redirect('treatments')

    return render(request, 'core/edit_treatment.html', {
        'treatment': treatment,
        'patients': Patient.objects.all(),
        'doctors': Doctor.objects.all()
    })


def delete_treatment(request, id):
    treatment = get_object_or_404(Treatment, id=id)

    if request.method == 'POST':
        treatment.delete()
        messages.success(request, 'Treatment deleted!')

    return redirect('treatments')


# MEDICINES

def medicines(request):
    today = timezone.localdate()

    medicine_list = Medicine.objects.all()

    # Search by medicine name or company
    search_query = request.GET.get('search', '').strip()

    if search_query:
        medicine_list = medicine_list.filter(
            Q(name__icontains=search_query) |
            Q(company__icontains=search_query)
        )

    # Filter medicines by status
    selected_status = request.GET.get('status', 'all')

    if selected_status == 'low_stock':
        medicine_list = medicine_list.filter(quantity__lte=10)

    elif selected_status == 'expired':
        medicine_list = medicine_list.filter(expiry_date__lt=today)

    elif selected_status == 'valid':
        medicine_list = medicine_list.filter(expiry_date__gte=today)

    if request.method == 'POST':
        Medicine.objects.create(
            name=request.POST.get('name'),
            company=request.POST.get('company'),
            quantity=request.POST.get('quantity'),
            price=request.POST.get('price'),
            expiry_date=request.POST.get('expiry_date')
        )
        messages.success(request, 'Medicine added successfully!')
        return redirect('medicines')

    return render(request, 'core/medicines.html', {
        'medicines': medicine_list,
        'search_query': search_query,
        'selected_status': selected_status,
        'today': today,
    })


def edit_medicine(request, id):
    medicine = get_object_or_404(Medicine, id=id)

    if request.method == 'POST':
        medicine.name = request.POST.get('name')
        medicine.company = request.POST.get('company')
        medicine.quantity = request.POST.get('quantity')
        medicine.price = request.POST.get('price')
        medicine.expiry_date = request.POST.get('expiry_date')
        medicine.save()

        messages.success(request, 'Medicine updated!')
        return redirect('medicines')

    return render(request, 'core/edit_medicine.html', {'medicine': medicine})


def delete_medicine(request, id):
    medicine = get_object_or_404(Medicine, id=id)

    if request.method == 'POST':
        medicine.delete()
        messages.success(request, 'Medicine deleted!')

    return redirect('medicines')


# BILLING

def billings(request):
    if request.method == 'POST':
        try:
            total = Decimal(request.POST.get('total_amount', '0'))
            paid = Decimal(request.POST.get('paid_amount', '0'))

            if total <= 0 or paid < 0 or paid > total:
                messages.error(request, 'Please enter valid bill amounts!')
                return redirect('billings')
        except (InvalidOperation, TypeError):
            messages.error(request, 'Invalid bill amount!')
            return redirect('billings')

        status = 'Paid' if paid == total else ('Unpaid' if paid == 0 else 'Partial')

        Billing.objects.create(
            patient_id=request.POST.get('patient'),
            description=request.POST.get('description'),
            total_amount=total,
            paid_amount=paid,
            bill_date=request.POST.get('bill_date'),
            payment_status=status
        )
        messages.success(request, 'Bill created successfully!')
        return redirect('billings')

    return render(request, 'core/billings.html', {
        'bills': Billing.objects.select_related('patient').all(),
        'patients': Patient.objects.all()
    })


def edit_billing(request, id):
    bill = get_object_or_404(Billing, id=id)

    if request.method == 'POST':
        try:
            total = Decimal(request.POST.get('total_amount', '0'))
            paid = Decimal(request.POST.get('paid_amount', '0'))

            if total <= 0 or paid < 0 or paid > total:
                messages.error(request, 'Please enter valid bill amounts!')
                return redirect('edit_billing', id=id)
        except (InvalidOperation, TypeError):
            messages.error(request, 'Invalid bill amount!')
            return redirect('edit_billing', id=id)

        status = 'Paid' if paid == total else ('Unpaid' if paid == 0 else 'Partial')

        bill.patient_id = request.POST.get('patient')
        bill.description = request.POST.get('description')
        bill.total_amount = total
        bill.paid_amount = paid
        bill.bill_date = request.POST.get('bill_date')
        bill.payment_status = status
        bill.save()

        messages.success(request, 'Bill updated successfully!')
        return redirect('billings')

    return render(request, 'core/edit_billing.html', {
        'bill': bill,
        'patients': Patient.objects.all()
    })


def delete_billing(request, id):
    bill = get_object_or_404(Billing, id=id)

    if request.method == 'POST':
        bill.delete()
        messages.success(request, 'Bill deleted successfully!')

    return redirect('billings')


# MEDICAL HISTORY

def medical_histories(request):
    if request.method == 'POST':
        MedicalHistory.objects.create(
            patient_id=request.POST.get('patient'),
            previous_illness=request.POST.get('previous_illness'),
            previous_surgery=request.POST.get('previous_surgery'),
            allergies=request.POST.get('allergies'),
            chronic_diseases=request.POST.get('chronic_diseases'),
            medical_notes=request.POST.get('medical_notes'),
            record_date=request.POST.get('record_date')
        )
        messages.success(request, 'Medical history added successfully!')
        return redirect('medical_histories')

    return render(request, 'core/medical_histories.html', {
        'histories': MedicalHistory.objects.select_related('patient').all(),
        'patients': Patient.objects.all()
    })


def delete_medical_history(request, id):
    history = get_object_or_404(MedicalHistory, id=id)

    if request.method == 'POST':
        history.delete()
        messages.success(request, 'Medical history deleted!')

    return redirect('medical_histories')
