import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name='ContactMessage',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),('name',models.CharField(max_length=150)),('email',models.EmailField(max_length=254)),('phone',models.CharField(blank=True,max_length=20)),('subject',models.CharField(max_length=180)),('message',models.TextField()),('created_at',models.DateTimeField(auto_now_add=True)),('is_read',models.BooleanField(default=False))],
        ),
        migrations.CreateModel(
            name='Doctor',
            fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('name',models.CharField(max_length=150,unique=True)),('specialty',models.CharField(blank=True,default='Consultant',max_length=120)),('qualification',models.CharField(blank=True,max_length=180)),('photo',models.CharField(blank=True,help_text='Static asset path, e.g. assets/img/team/1.jpg',max_length=255)),('is_active',models.BooleanField(default=True)),('created_at',models.DateTimeField(auto_now_add=True))],
        ),
        migrations.CreateModel(
            name='Patient',
            fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('patient_number',models.CharField(blank=True,max_length=24,unique=True)),('full_name',models.CharField(max_length=150)),('date_of_birth',models.DateField(blank=True,null=True)),('gender',models.CharField(blank=True,max_length=20)),('phone',models.CharField(max_length=20)),('email',models.EmailField(blank=True,max_length=254)),('address',models.TextField(blank=True)),('created_at',models.DateTimeField(auto_now_add=True)),('user',models.OneToOneField(blank=True,null=True,on_delete=django.db.models.deletion.SET_NULL,related_name='patient_record',to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name='UserProfile',
            fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('role',models.CharField(choices=[('PATIENT','Patient'),('DOCTOR','Doctor'),('RECEPTIONIST','Receptionist'),('ADMIN','Administrator')],default='PATIENT',max_length=20)),('phone',models.CharField(blank=True,max_length=20)),('user',models.OneToOneField(on_delete=django.db.models.deletion.CASCADE,related_name='hospital_profile',to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name='Appointment',
            fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('appointment_date',models.DateField()),('time_slot',models.CharField(choices=[('08:00-10:00','8–10 AM'),('10:00-12:00','10 AM–12 PM'),('12:00-14:00','12–2 PM'),('14:00-16:00','2–4 PM'),('16:00-18:00','4–6 PM'),('18:00-20:00','6–8 PM'),('20:00-22:00','8–10 PM')],max_length=20)),('department',models.CharField(blank=True,max_length=120)),('reason',models.CharField(max_length=255)),('status',models.CharField(choices=[('REQUESTED','Requested'),('CONFIRMED','Confirmed'),('COMPLETED','Completed'),('CANCELLED','Cancelled')],default='REQUESTED',max_length=20)),('created_at',models.DateTimeField(auto_now_add=True)),('doctor',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='appointments',to='hospital.doctor')),('patient',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='appointments',to='hospital.patient'))],
        ),
        migrations.CreateModel(
            name='MedicalRecord',
            fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('visit_date',models.DateField(default=django.utils.timezone.localdate)),('diagnosis',models.TextField()),('treatment',models.TextField(blank=True)),('notes',models.TextField(blank=True)),('created_at',models.DateTimeField(auto_now_add=True)),('doctor',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='medical_records',to='hospital.doctor')),('patient',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='medical_records',to='hospital.patient'))],
        ),
    ]
