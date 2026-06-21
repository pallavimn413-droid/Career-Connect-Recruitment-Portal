from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, CandidateProfile, RecruiterProfile,Job,Application

admin.site.register(User, UserAdmin)
admin.site.register(CandidateProfile)
admin.site.register(RecruiterProfile)
admin.site.register(Job)
admin.site.register(Application)