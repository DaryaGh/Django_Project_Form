from django.core.validators import RegexValidator
from django.db import models
import datetime
from Form.choices import *

class FormSubmission(models.Model):
    title = models.CharField(max_length=100, choices=TITLE_CHOICES, blank=True, null=True, default="")
    first_name = models.CharField(max_length=512, blank=True, null=True)
    last_name = models.CharField(max_length=512, blank=True, null=True)
    national_code = models.CharField(max_length=10, blank=True, null=True)
    score = models.IntegerField(blank=True, null=True)
    email = models.EmailField(max_length=512, blank=True, null=True, unique=True)
    subject = models.CharField(max_length=1024, blank=True, null=True)
    phone_regex = RegexValidator(regex=r'^09\d{9}$')
    mobile = models.CharField(max_length=11, validators=[phone_regex], blank=True, null=True)
    description = models.TextField(null=True, blank=True)
    color = models.CharField(max_length=1024, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    appointment = models.DateTimeField(blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=100, choices=GENDER_CHOICES, blank=True, null=True)
    is_active = models.BooleanField(default=True, blank=True, null=True)
    status = models.CharField(max_length=100, default="", blank=True, null=True, choices=STATUS_CHOICES)
    priority = models.CharField(max_length=100, default="", blank=True, null=True, choices=PRIORITY_CHOICES)
    address = models.TextField(blank=True, null=True)
    postal_code = models.CharField(max_length=10, blank=True, null=True)
    province = models.CharField(max_length=100, blank=True, null=True, choices=PROVINCE_CHOICES, default="")
    city = models.CharField(max_length=100, blank=True, null=True, choices=CITY_CHOICES, default="")
    education = models.CharField(max_length=100, choices=EDUCATION_CHOICES, blank=True, null=True)
    major = models.CharField(max_length=100, blank=True, null=True)
    work_experience = models.IntegerField(blank=True, null=True)
    job_history = models.TextField(blank=True, null=True)
    skills = models.TextField(blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    project_title = models.CharField(max_length=200, blank=True)
    project_description = models.TextField(blank=True, null=True)
    deadline = models.DateField(null=True, blank=True)
    agree_to_terms = models.BooleanField(blank=True, null=True)
    newsletter_subscription = models.BooleanField(default=False, blank=True, null=True)
    created_date = models.DateTimeField(auto_now_add=True, editable=False, null=True, blank=True)
    updated_date = models.DateTimeField(auto_now=True, editable=False, null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        verbose_name = 'Form Information'
        verbose_name_plural = 'Form Information'
        ordering = ['-created_date']

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.email}"

    # متد برای گرفتن لیست مهارت‌ها
    def get_skills_list(self):
        if self.skills:
            return [skill.strip() for skill in self.skills.split(',')]
        return []

    # متد برای تنظیم مهارت‌ها
    def set_skills(self, skills_list):
        self.skills = ', '.join(skills_list)


    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def age(self):
        if self.birth_date:
            today = datetime.date.today()
            return today.year - self.birth_date.year - (
                    (today.month, today.day) < (self.birth_date.month, self.birth_date.day)
            )
        return None