from datetime import date
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.db.models import Count
from django.shortcuts import render, redirect
from django.utils import timezone
from .forms import AppointmentForm, ContactForm, RegistrationForm
from .models import Appointment, ContactMessage, Doctor, MedicalRecord, Patient, UserProfile

PUBLIC_PAGES={"index","about","gallery","blog","privacy","terms"}
def page(request,page):
    if page not in PUBLIC_PAGES: return redirect("index.html")
    context={"doctors":Doctor.objects.filter(is_active=True).order_by("name")[:3]} if page == "index" else {}
    return render(request,f"hospital/{page}.html",context)

def doctors_page(request): return render(request,"hospital/doctors.html",{"doctors":Doctor.objects.filter(is_active=True).order_by("name")})

def appointment_page(request):
    form=AppointmentForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        d=form.cleaned_data
        patient=Patient.objects.filter(email=d["email"]).order_by("id").first() if d["email"] else None
        if patient is None: patient=Patient.objects.create(full_name=d["patient_name"],phone=d["phone"],email=d["email"])
        Appointment.objects.create(patient=patient,doctor=d["doctor"],appointment_date=d["appointment_date"],time_slot=d["time_slot"],department=d["department"],reason=d["reason"])
        messages.success(request,"Your appointment request has been saved. The hospital team will contact you to confirm it.")
        return redirect("appointment.html")
    return render(request,"hospital/appointment.html",{"form":form})

def contact_page(request):
    form=ContactForm(request.POST or None)
    if request.method=="POST" and form.is_valid(): form.save(); messages.success(request,"Your message has been received."); return redirect("contact.html")
    return render(request,"hospital/contact.html",{"form":form})

def registration_page(request):
    form=RegistrationForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        d=form.cleaned_data; user=User.objects.create_user(username=d["email"],email=d["email"],password=d["password"],first_name=d["first_name"],last_name=d["last_name"])
        UserProfile.objects.create(user=user,role="PATIENT",phone=d["phone"]); Patient.objects.create(user=user,full_name=f"{d['first_name']} {d['last_name']}",phone=d["phone"],email=d["email"]); messages.success(request,"Account created. Please sign in."); return redirect("login.html")
    return render(request,"hospital/registration.html",{"form":form})

def login_page(request):
    from django.contrib.auth.forms import AuthenticationForm
    form=AuthenticationForm(request,data=request.POST or None)
    form.fields["username"].label="Email"
    form.fields["username"].widget.attrs.update({"class":"form-control","placeholder":"you@example.com"})
    form.fields["password"].widget.attrs.update({"class":"form-control","placeholder":"Password"})
    if request.method=="POST" and form.is_valid(): login(request,form.get_user()); return redirect("dashboard" if form.get_user().is_staff else "index.html")
    return render(request,"hospital/login.html",{"form":form})

def logout_page(request): logout(request); return redirect("index.html")

def staff_required(view): return login_required(user_passes_test(lambda u:u.is_staff)(view))

@staff_required
def dashboard(request):
    stats={"Patients":Patient.objects.count(),"Doctors":Doctor.objects.filter(is_active=True).count(),"Appointments":Appointment.objects.count(),"Pending requests":Appointment.objects.filter(status="REQUESTED").count()}
    return render(request,"hospital/dashboard.html",{"stats":stats})

@staff_required
def patients_list(request):
    rows=[[p.patient_number,p.full_name,p.phone,p.email or "—",p.created_at.strftime("%d %b %Y")] for p in Patient.objects.order_by("-created_at")[:500]]
    return render(request,"hospital/table.html",{"title":"Patients","headings":["Patient ID","Name","Phone","Email","Registered"],"rows":rows})

@staff_required
def doctors_manage(request):
    rows=[[d.name,d.specialty,d.qualification or "—","Active" if d.is_active else "Inactive"] for d in Doctor.objects.order_by("name")]
    return render(request,"hospital/table.html",{"title":"Doctors","headings":["Name","Specialty","Qualification","Status"],"rows":rows})

@staff_required
def appointments_list(request):
    rows=[[a.patient.patient_number,a.patient.full_name,a.doctor.name,a.appointment_date.strftime("%d %b %Y"),a.get_time_slot_display(),a.get_status_display()] for a in Appointment.objects.select_related("patient","doctor").order_by("-created_at")[:500]]
    return render(request,"hospital/table.html",{"title":"Appointments","headings":["Patient ID","Patient","Doctor","Date","Slot","Status"],"rows":rows})

@staff_required
def records_list(request):
    rows=[[r.patient.patient_number,r.patient.full_name,r.doctor.name,r.visit_date.strftime("%d %b %Y"),r.diagnosis[:100]] for r in MedicalRecord.objects.select_related("patient","doctor").order_by("-visit_date")[:500]]
    return render(request,"hospital/table.html",{"title":"Medical Records","headings":["Patient ID","Patient","Doctor","Visit date","Diagnosis"],"rows":rows})

@staff_required
def reports_page(request):
    from django.db.models.functions import TruncMonth
    monthly=list(Appointment.objects.annotate(month=TruncMonth("appointment_date")).values("month").annotate(total=Count("id")).order_by("month"))
    rows=[[x["month"].strftime("%B %Y"),x["total"]] for x in monthly if x["month"]]
    return render(request,"hospital/table.html",{"title":"Monthly Appointment Report","headings":["Month","Appointments"],"rows":rows})
