from django.contrib import admin
from .models import Appointment, ContactMessage, Doctor, MedicalRecord, Patient, UserProfile
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin): list_display=("name","specialty","qualification","is_active"); list_filter=("is_active","specialty"); search_fields=("name","specialty")
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin): list_display=("patient_number","full_name","phone","email","created_at"); search_fields=("patient_number","full_name","phone","email")
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin): list_display=("patient","doctor","appointment_date","time_slot","status"); list_filter=("status","appointment_date","doctor"); search_fields=("patient__full_name","patient__patient_number")
admin.site.register([MedicalRecord,ContactMessage,UserProfile])
