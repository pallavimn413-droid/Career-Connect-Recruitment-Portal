from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User,CandidateProfile,RecruiterProfile,Job

class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'user_type', 'password1', 'password2']
    
class CandidateProfileForm(forms.ModelForm):
    class Meta:
        model = CandidateProfile
        fields = [
            'full_name',
            'phone',
            'skills',
            'education',
            'experience',
            'resume'
        ]

class RecruiterProfileForm(forms.ModelForm):
    class Meta:
        model = RecruiterProfile

        fields = [
            'company_name',
            'company_description',
            'company_website',
            'company_location'
        ]

class JobForm(forms.ModelForm):
    class Meta:
        model = Job

        fields = [
            'title',
            'description',
            'skills_required',
            'location',
            'salary'
        ]