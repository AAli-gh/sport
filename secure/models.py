from django.db import models
from django.core.validators import RegexValidator
import re



phone_regex = RegexValidator(
    regex=r"^(?:(?:\+|00)98|0)?9\d{9}$",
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
    # name = models.CharField(max_length=20, null=False , blank=False)
    # phone_number = models.CharField(validators=[phone_regex], max_length=13, blank=False)
    # def save(self, *args, **kwargs):
    #     # Use regular expression to extract only the digits from the phone number
    #     digits_only = re.sub(r'\D', '', self.phone_number)
    #     if self.phone_number.startswith("98"):
    #     # Prepend "0" to the extracted digits to remove the country code
    #         digits_only = "0" + digits_only[2:]
    #     formatted_number = digits_only.lstrip('0')
    #     self.phone_number = formatted_number
    #     super().save(*args, **kwargs)

    password = models.CharField(max_length=128,  null=False)#validators=[password_validator],
    Add_Time = models.DateTimeField(auto_now =True , editable=False)
    

    def __str__(self):
        return self.username


class Ticket(models.Model):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
    )
    Shanbe = 'شنبه'
    yekshanbeh= 'یکشنبه'
    doshanbeh = 'دوشنبه'
    seshanbe = 'سه شنبه'
    charshanbeh = 'چهارشنبه'
    pangshanbeh = 'پنج شنبه'
    jome = 'جمعه'

    DAY_CHOICES = [
        (Shanbe, 'شنبه'),
        (yekshanbeh, 'یکشنبه'),
        (doshanbeh, 'دوشنبه'),
        (seshanbe, 'سه شنبه'),
        (charshanbeh,  'چهارشنبه'),
        (pangshanbeh, 'پنج شنبه'),
        (jome, 'جمعه'),
    ]
    day_name = models.CharField(max_length=20, choices=DAY_CHOICES)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    Pool_price = models.PositiveBigIntegerField()
    Massage_price = models.PositiveBigIntegerField()
    quantity = models.PositiveIntegerField(default=0)
    start_time = models.CharField(max_length=2)
    end_time = models.CharField(max_length=2)
    
    class Meta:
        unique_together = (("day_name","gender"),)


class Exercise(models.Model):
    title = models.CharField(max_length=200)
    target_muscle = models.CharField(max_length=100)
    description = models.TextField()
    correct_form_guide = models.TextField()
    video_url = models.URLField(blank=True, null=True)
    image_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class WorkoutProgram(models.Model):
    title = models.CharField(max_length=200)
    goal = models.CharField(max_length=200)
    description = models.TextField()
    difficulty_level = models.CharField(max_length=50, choices=[
        ('Beginner', 'مبتدی'),
        ('Intermediate', 'متوسط'),
        ('Advanced', 'پیشرفته'),
    ], default='Beginner')
    exercises = models.ManyToManyField(Exercise, related_name='workout_programs', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=100, default='ادمین')
    category = models.CharField(max_length=100, default='ورزشی')
    image_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Reservation(models.Model):
    user_profile = models.ForeignKey(profile, on_delete=models.CASCADE, related_name='reservations')
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name='reservations')
    reserved_at = models.DateTimeField(auto_now_add=True)
    include_massage = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=[
        ('Confirmed', 'تایید شده'),
        ('Cancelled', 'لغو شده'),
        ('Pending', 'در انتظار'),
    ], default='Confirmed')

    def __str__(self):
        return f"Reservation {self.id} for {self.user_profile.username}"
