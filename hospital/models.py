from django.conf import settings
from django.db import models
from django.utils import timezone

class UserProfile(models.Model):
    ROLE_CHOICES = [("PATIENT","Patient"),("DOCTOR","Doctor"),("RECEPTIONIST","Receptionist"),("ADMIN","Administrator")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="hospital_profile")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="PATIENT")
    phone = models.CharField(max_length=20, blank=True)
    def __str__(self): return f"{self.user.username} ({self.role})"

class Doctor(models.Model):
    name = models.CharField(max_length=150, unique=True)
    specialty = models.CharField(max_length=120, blank=True, default="Consultant")
    qualification = models.CharField(max_length=180, blank=True)
    photo = models.CharField(max_length=255, blank=True, help_text="Static asset path, e.g. assets/img/team/1.jpg")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class Patient(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="patient_record")
    patient_number = models.CharField(max_length=24, unique=True, blank=True)
    full_name = models.CharField(max_length=150)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=20, blank=True)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def save(self, *args, **kwargs):
        if not self.patient_number: self.patient_number = f"AH-{timezone.now():%y%m%d}-{Patient.objects.count()+1:05d}"
        super().save(*args, **kwargs)
    def __str__(self): return f"{self.patient_number} - {self.full_name}"

class Appointment(models.Model):
    STATUS_CHOICES = [("REQUESTED","Requested"),("CONFIRMED","Confirmed"),("COMPLETED","Completed"),("CANCELLED","Cancelled")]
    SLOT_CHOICES = [("08:00-10:00","8–10 AM"),("10:00-12:00","10 AM–12 PM"),("12:00-14:00","12–2 PM"),("14:00-16:00","2–4 PM"),("16:00-18:00","4–6 PM"),("18:00-20:00","6–8 PM"),("20:00-22:00","8–10 PM")]
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="appointments")
    doctor = models.ForeignKey(Doctor, on_delete=models.PROTECT, related_name="appointments")
    appointment_date = models.DateField()
    time_slot = models.CharField(max_length=20, choices=SLOT_CHOICES)
    department = models.CharField(max_length=120, blank=True)
    reason = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="REQUESTED")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.patient.full_name} - {self.appointment_date} ({self.status})"

class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="medical_records")
    doctor = models.ForeignKey(Doctor, on_delete=models.PROTECT, related_name="medical_records")
    visit_date = models.DateField(default=timezone.localdate)
    diagnosis = models.TextField()
    treatment = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.patient.full_name} - {self.visit_date}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=180)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    def __str__(self): return f"{self.subject} from {self.name}"
