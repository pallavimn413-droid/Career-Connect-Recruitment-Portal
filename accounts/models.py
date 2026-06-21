from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    USER_TYPES = (
        ('candidate', 'Candidate'),
        ('recruiter', 'Recruiter'),
    )

    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPES,
        default='candidate'
    )
class CandidateProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    skills = models.TextField()
    education = models.TextField()
    experience = models.TextField()
    resume = models.FileField(
    upload_to='resumes/',
    blank=True,
    null=True
)

    def __str__(self):
        return self.full_name
    

class RecruiterProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    company_name = models.CharField(max_length=200)
    company_description = models.TextField()
    company_website = models.URLField()
    company_location = models.CharField(max_length=200)

    def __str__(self):
        return self.company_name
    
class Job(models.Model):
    recruiter = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=100)
    description = models.TextField()
    skills_required = models.TextField()
    location = models.CharField(max_length=100)
    salary = models.CharField(max_length=50)

    def __str__(self):
        return self.title
    
class Application(models.Model):
    candidate = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )

    applied_on = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.candidate.username} - {self.job.title}"