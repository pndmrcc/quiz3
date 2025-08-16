from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model

CustomUser = get_user_model()

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'username', 'email', 'phone_number']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise ValidationError("Passwords do not match.")

        email = cleaned_data.get("email")
        # Example email: quiz3@objor.com
        if not email.endswith('@objor.com'):
            raise ValidationError("Please use an email ending with '@objor.com'.")

        username = cleaned_data.get("username")
        email = cleaned_data.get("email")
        phone_number = cleaned_data.get("phone_number")

        if CustomUser.objects.filter(username=username).exists():
            raise ValidationError("This username is already taken.")
        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError("This email is already registered.")
        if phone_number and CustomUser.objects.filter(phone_number=phone_number).exists():
            raise ValidationError("This phone number is already registered.")

        return cleaned_data