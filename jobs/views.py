from django.views.generic import UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.db.models import Q
from .models import Job, JobApplicant
from .forms import ResumeUploadForm
from django.shortcuts import render, get_object_or_404, redirect

# Example for object or queryset: jobObjor
def job_list_view(request):
    query = request.GET.get('q')
    jobs = Job.objects.all()
    if query:
        jobs = jobs.filter(
            Q(job_title__icontains=query) |
            Q(job_description__icontains=query) |
            Q(location__icontains=query)
        ).distinct()
    return render(request, 'jobs/job_list.html', {'jobs': jobs, 'query': query})


@login_required
def job_detail_view(request, pk):
    job = get_object_or_404(Job, pk=pk)
    is_admin = request.user.is_authenticated and request.user.admin
    applicants = None
    form = ResumeUploadForm()

    if is_admin:
        applicants = JobApplicant.objects.filter(job=job)

    return render(request, 'jobs/job_detail.html', {
        'job': job,
        'is_admin': is_admin,
        'applicants': applicants,
        'form': form,
    })


@method_decorator(login_required, name='dispatch')
class JobUpdateView(UpdateView):
    model = Job
    fields = ['job_title', 'job_description', 'min_offer', 'max_offer', 'location']
    template_name = 'jobs/job_update.html'
    success_url = reverse_lazy('job_list')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.admin:
            return redirect('job_list')
        return super().dispatch(request, *args, **kwargs)


@method_decorator(login_required, name='dispatch')
class JobDeleteView(DeleteView):
    model = Job
    template_name = 'jobs/job_confirm_delete.html'
    success_url = reverse_lazy('job_list')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.admin:
            return redirect('job_list')
        return super().dispatch(request, *args, **kwargs)


@login_required
def apply_for_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if not request.user.admin:
        if request.method == 'POST':
            form = ResumeUploadForm(request.POST, request.FILES)
            if form.is_valid():
                JobApplicant.objects.create(
                    user=request.user,
                    job=job,
                    resume=request.FILES['resume']
                )
                return redirect('job_detail', pk=pk)
    return redirect('job_detail', pk=pk)