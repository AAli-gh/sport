from django.db import models
from django.core.validators import RegexValidator



phone_regex = RegexValidator(
    regex="^(?:(?:\+|00)98|0)?9\d{9}$",
    message="Please enter a valid Iranian phone number."
)
class profile(models.Model):
    email = models.EmailField(max_length=50, null=False, unique=True , blank=False)
    username = models.CharField(max_length=200, null=False, unique=True , blank=False)
    name = models.CharField(max_length=20, null=False , blank=False)
    phone_number = models.CharField(validators=[phone_regex], max_length=13, blank=True)
    password = models.CharField(max_length=100,  null=False)
    Add_Time = models.DateTimeField(auto_now =True , editable=False)
    confirm =  models.BooleanField(default = False)
    def __str__(self):
        return self.title
