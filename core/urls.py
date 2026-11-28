from django.urls import path
from . import views
from . import dashboard_views
from . import print_views
from . import prescription_views
from . import prescription_print_views

urlpatterns = [
    path('', dashboard_views.dashboard, name='dashboard'),

    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('doctors/', views.doctors, name='doctors'),
    path('doctors/edit/<int:id>/', views.edit_doctor, name='edit_doctor'),
    path('doctors/delete/<int:id>/', views.delete_doctor, name='delete_doctor'),

    path('patients/', views.patients, name='patients'),
    path('patients/edit/<int:id>/', views.edit_patient, name='edit_patient'),
    path('patients/delete/<int:id>/', views.delete_patient, name='delete_patient'),

    path('appointments/', views.appointments, name='appointments'),
    path('appointments/edit/<int:id>/', views.edit_appointment, name='edit_appointment'),
    path('appointments/delete/<int:id>/', views.delete_appointment, name='delete_appointment'),

    path('treatments/', views.treatments, name='treatments'),
    path('treatments/edit/<int:id>/', views.edit_treatment, name='edit_treatment'),
    path('treatments/delete/<int:id>/', views.delete_treatment, name='delete_treatment'),

    path('medicines/', views.medicines, name='medicines'),
    path('medicines/edit/<int:id>/', views.edit_medicine, name='edit_medicine'),
    path('medicines/delete/<int:id>/', views.delete_medicine, name='delete_medicine'),

    path('billings/', views.billings, name='billings'),
    path('billings/edit/<int:id>/', views.edit_billing, name='edit_billing'),
    path('billings/delete/<int:id>/', views.delete_billing, name='delete_billing'),
    path('billings/print/<int:id>/', print_views.print_bill, name='print_bill'),

    path('medical-histories/', views.medical_histories, name='medical_histories'),
    path('medical-histories/delete/<int:id>/', views.delete_medical_history, name='delete_medical_history'),

    path('prescriptions/', prescription_views.prescriptions, name='prescriptions'),
    path('prescriptions/delete/<int:id>/', prescription_views.delete_prescription, name='delete_prescription'),
    path('prescriptions/print/<int:id>/', prescription_print_views.print_prescription, name='print_prescription'),
]
