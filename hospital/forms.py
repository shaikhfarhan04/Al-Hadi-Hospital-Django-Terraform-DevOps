from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from .models import Appointment, ContactMessage, Doctor, Patient

class StyledFormMixin:
    def style_fields(self):
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "form-control")

class AppointmentForm(StyledFormMixin, forms.Form):
    patient_name = forms.CharField(max_length=150, widget=forms.TextInput(attrs={"placeholder":"Your full name"}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={"placeholder":"you@example.com"}))
    phone = forms.CharField(max_length=20, widget=forms.TextInput(attrs={"placeholder":"+91 ..."}))
    reason = forms.CharField(max_length=255, widget=forms.TextInput(attrs={"placeholder":"Consultation, follow-up, etc."}))
    doctor = forms.ModelChoiceField(queryset=Doctor.objects.filter(is_active=True), empty_label="Select a doctor")
    appointment_date = forms.DateField(widget=forms.DateInput(attrs={"type":"date"}))
    time_slot = forms.ChoiceField(choices=[("", "Select a time slot")]+Appointment.SLOT_CHOICES)
    department = forms.CharField(max_length=120, required=False)
    def __init__(self,*args,**kwargs): super().__init__(*args,**kwargs); self.style_fields()
    def clean_appointment_date(self):
        from django.utils import timezone
        value=self.cleaned_data["appointment_date"]
        if value < timezone.localdate(): raise forms.ValidationError("Please choose today or a future date.")
        return value

class ContactForm(StyledFormMixin, forms.ModelForm):
    class Meta: model=ContactMessage; fields=["name","email","subject","phone","message"]; widgets={"message":forms.Textarea(attrs={"rows":4})}
    def __init__(self,*args,**kwargs): super().__init__(*args,**kwargs); self.style_fields()

class RegistrationForm(StyledFormMixin, forms.Form):
    first_name=forms.CharField(max_length=150)
    last_name=forms.CharField(max_length=150)
    email=forms.EmailField()
    phone=forms.CharField(max_length=20)
    password=forms.CharField(widget=forms.PasswordInput)
    confirm_password=forms.CharField(widget=forms.PasswordInput)
    def __init__(self,*args,**kwargs): super().__init__(*args,**kwargs); self.style_fields()
    def clean(self):
        data=super().clean()
        if data.get("password") and data.get("confirm_password") and data["password"] != data["confirm_password"]: self.add_error("confirm_password","Passwords do not match.")
        if data.get("email") and User.objects.filter(username=data["email"]).exists(): self.add_error("email","An account with this email already exists.")
        return data
