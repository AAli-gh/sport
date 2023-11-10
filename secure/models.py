from django.db import models
from django.core.validators import RegexValidator
import re



phone_regex = RegexValidator(
    regex="^(?:(?:\+|00)98|0)?9\d{9}$",
    message="Please enter a valid Iranian phone number."
)

password_validator = RegexValidator(
    regex=r'^(?=.*\d)(?=.*[a-z])(?=.*[A-Z])(?=.*[^\w\s]).{8,}$',
    message="Passwords must be at least 8 characters long and contain "
            "at least one digit, one lowercase letter, one uppercase "
            "letter, and one non-alphanumeric character.",
)


class profile(models.Model):
    email = models.EmailField(max_length=50, null=False, unique=True , blank=False)
    username = models.CharField(max_length=200, null=False, unique=True , blank=False)
    name = models.CharField(max_length=20, null=False , blank=False)
    phone_number = models.CharField(validators=[phone_regex], max_length=13, blank=True)
    def save(self, *args, **kwargs):
        # Use regular expression to extract only the digits from the phone number
        digits_only = re.sub(r'\D', '', self.phone_number)
        if self.phone_number.startswith("98"):
        # Prepend "0" to the extracted digits to remove the country code
            digits_only = "0" + digits_only[2:]
        formatted_number = digits_only.lstrip('0')
        self.phone_number = formatted_number
        super().save(*args, **kwargs)

    password = models.CharField(max_length=128, validators=[password_validator], null=False)
    Add_Time = models.DateTimeField(auto_now =True , editable=False)
    confirm =  models.BooleanField(default = False)

    def __str__(self):
        return self.username
