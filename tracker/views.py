from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import JobApplication
from .forms import JobApplicationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator
# Create your views here.
@login_required
def home(request):
    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')

    applications = JobApplication.objects.filter(
        user=request.user,
        company_name__icontains=search_query
    )
    if status_filter:
        applications = applications.filter(status=status_filter)

    total_applications = JobApplication.objects.filter(
    user=request.user
     ).count()

    applied_count = JobApplication.objects.filter(
    user=request.user,
    status='Applied'
     ).count()
    interview_count = JobApplication.objects.filter(
    user=request.user,
    status='Interview'
    ).count()

    rejected_count = JobApplication.objects.filter(
    user=request.user,
    status='Rejected'
    ).count()

    selected_count = JobApplication.objects.filter(
    user=request.user,
    status='Selected'
    ).count()

    paginator = Paginator(applications, 5)
    
    page_number = request.GET.get('page')
    
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'tracker/home.html', {
    'applications': page_obj,
    'page_obj': page_obj,
    'total_applications': total_applications,
    'applied_count': applied_count,
    'interview_count': interview_count,
    'rejected_count': rejected_count,
    'selected_count': selected_count,
    })

   

@login_required
def add_application(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            return redirect('home')

    else:
        form = JobApplicationForm()

    return render(request, 'tracker/add_application.html', {
        'form': form
    })

@login_required
def edit_application(request, id):
    application = get_object_or_404(
    JobApplication,
    id=id,
    user=request.user)

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, instance=application)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = JobApplicationForm(instance=application)

    return render(request, 'tracker/edit_application.html', {
        'form': form
    })

@login_required
def delete_application(request,id):
    application = get_object_or_404(
    JobApplication,
    id=id,
    user=request.user
)

    if request.method == 'POST':
        application.delete()
        return redirect('home')

    return render(request,'tracker/delete_application.html',{'application':application} )
