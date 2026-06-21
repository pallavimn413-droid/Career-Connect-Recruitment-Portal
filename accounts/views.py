from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .forms import UserRegisterForm,CandidateProfileForm,RecruiterProfileForm,JobForm
from django.contrib.auth import logout
from .models import CandidateProfile,RecruiterProfile,Job,Application

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('register')
    else:
        form = UserRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

   
    return render(request, 'accounts/login.html')

from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html', {
        'user': request.user
    })

def user_logout(request):
    logout(request)
    return redirect('login')
@login_required
def create_profile(request):
    if request.method == 'POST':
        form = CandidateProfileForm(request.POST, request.FILES)

        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()

            return redirect('dashboard')

    else:
        form = CandidateProfileForm()

    return render(request, 'accounts/create_profile.html', {'form': form})

@login_required
def view_profile(request):
    profile = CandidateProfile.objects.filter(
        user=request.user
    ).first()

    if profile is None:
        return redirect('create_profile')

    return render(
        request,
        'accounts/view_profile.html',
        {'profile': profile}
    )

@login_required
def edit_profile(request):
    profile = CandidateProfile.objects.get(user=request.user)

    if request.method == 'POST':
        form = CandidateProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('profile')

    else:
        form = CandidateProfileForm(instance=profile)

    return render(
        request,
        'accounts/edit_profile.html',
        {'form': form}
    )

@login_required
def create_recruiter_profile(request):
    if request.method == 'POST':
        form = RecruiterProfileForm(request.POST)

        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()

            return redirect('dashboard')

    else:
        form = RecruiterProfileForm()

    return render(
        request,
        'accounts/create_recruiter_profile.html',
        {'form': form}
    )
@login_required
def create_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user
            job.save()

            return redirect('dashboard')

    else:
        form = JobForm()

    return render(
        request,
        'accounts/create_job.html',
        {'form': form}
    )
@login_required
def view_jobs(request):
    jobs = Job.objects.all()

    return render(
        request,
        'accounts/view_jobs.html',
        {'jobs': jobs}
    )
@login_required
def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)

    Application.objects.get_or_create(
        candidate=request.user,
        job=job
    )

    return redirect('view_jobs')

@login_required
def view_applicants(request):
    applications = Application.objects.filter(
        job__recruiter=request.user
    )

    return render(
        request,
        'accounts/view_applicants.html',
        {'applications': applications}
    )

@login_required
def my_applications(request):
    applications = Application.objects.filter(
        candidate=request.user
    )

    return render(
        request,
        'accounts/my_applications.html',
        {'applications': applications}
    )