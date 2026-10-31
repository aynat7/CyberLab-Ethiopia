from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

User = get_user_model()


class StudentRegistrationForm(UserCreationForm):
    full_name = forms.CharField(max_length=150, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control form-control-cyber',
        'placeholder': 'e.g. Abebe Kebede'
    }))
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control form-control-cyber',
        'placeholder': 'student@university.edu.et'
    }))
    university = forms.CharField(max_length=150, required=False, widget=forms.TextInput(attrs={
        'class': 'form-control form-control-cyber',
        'placeholder': 'e.g. Addis Ababa University'
    }))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'full_name', 'email', 'university')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control form-control-cyber',
                'placeholder': 'Choose username'
            })
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('An account with this email address already exists.')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        full_name = self.cleaned_data.get('full_name', '')
        parts = full_name.split(' ', 1)
        user.first_name = parts[0]
        user.last_name = parts[1] if len(parts) > 1 else ''
        user.email = self.cleaned_data.get('email')
        user.university = self.cleaned_data.get('university')
        user.role = User.ROLE_STUDENT
        if commit:
            user.save()
        return user


class CyberLabLoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control form-control-cyber',
        'placeholder': 'Username or email'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control form-control-cyber',
        'placeholder': 'Enter your password'
    }))
