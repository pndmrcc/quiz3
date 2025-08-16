from django.urls import path
from .views import job_list_view, job_detail_view, JobUpdateView, JobDeleteView, apply_for_job

urlpatterns = [
    path('', job_list_view, name='job_list'),
    path('job/<int:pk>/', job_detail_view, name='job_detail'),
    path('job/<int:pk>/update/', JobUpdateView.as_view(), name='job_update'),
    path('job/<int:pk>/delete/', JobDeleteView.as_view(), name='job_delete'),
    path('job/<int:pk>/apply/', apply_for_job, name='apply_for_job'),
]