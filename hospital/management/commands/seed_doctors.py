from django.core.management.base import BaseCommand
from hospital.models import Doctor
class Command(BaseCommand):
    help = "Create the three Al-Hadi Hospital doctors if they do not exist."
    def handle(self,*args,**options):
        doctors=[("Dr. Vasim Umar Shaikh","Consultant","","assets/img/team/1.jpg"),("Dr. Parvez Umar Shaikh","Consultant","","assets/img/team/2.jpg"),("Dr. Jamila Parvez Shaikh","Consultant","","assets/img/team/3.jpg")]
        for name,specialty,qualification,photo in doctors:
            Doctor.objects.update_or_create(name=name,defaults={"specialty":specialty,"qualification":qualification,"photo":photo,"is_active":True})
        self.stdout.write(self.style.SUCCESS("Al-Hadi doctors are ready."))
