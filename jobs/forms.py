from django import forms
from .models import JobApplicant

class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = JobApplicant
        fields = ['resume']