import os
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError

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


class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = (
            'first_name',
            'last_name',
            'email',
            'university',
            'phone',
            'bio',
            'learning_goals',
            'github_profile',
            'linkedin_profile',
            'avatar',
        )
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': 'Email address'}),
            'university': forms.TextInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': 'e.g. Addis Ababa University'}),
            'phone': forms.TextInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': '+251 9... or +251 7...'}),
            'bio': forms.Textarea(attrs={'class': 'form-control form-control-cyber', 'rows': 3, 'placeholder': 'Tell us about your cybersecurity interests, certifications, or career goals...'}),
            'learning_goals': forms.Textarea(attrs={'class': 'form-control form-control-cyber', 'rows': 2, 'placeholder': 'e.g. Master Web Security & complete 5 hands-on labs this month...'}),
            'github_profile': forms.TextInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': 'https://github.com/username'}),
            'linkedin_profile': forms.TextInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': 'https://linkedin.com/in/username'}),
            'avatar': forms.FileInput(attrs={'class': 'form-control form-control-cyber'}),
        }

    def clean_avatar(self):
        avatar = self.cleaned_data.get('avatar')
        if avatar:
            # File size validation (max 3MB)
            if hasattr(avatar, 'size') and avatar.size > 3 * 1024 * 1024:
                raise ValidationError('Avatar image file size must not exceed 3MB.')
            
            # File extension validation
            ext = os.path.splitext(avatar.name)[1].lower()
            valid_extensions = ['.jpg', '.jpeg', '.png', '.webp', '.svg']
            if ext not in valid_extensions:
                raise ValidationError(f'Unsupported image format "{ext}". Allowed: JPG, PNG, WEBP, SVG.')
        return avatar


class StudentPasswordChangeForm(forms.Form):
    current_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': 'Current password'}),
        required=True
    )
    new_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': 'New password (min. 8 characters)'}),
        min_length=8,
        required=True
    )
    confirm_new_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control form-control-cyber', 'placeholder': 'Confirm new password'}),
        required=True
    )

    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_current_password(self):
        current_password = self.cleaned_data.get('current_password')
        if not self.user.check_password(current_password):
            raise ValidationError('Current password does not match.')
        return current_password

    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get('new_password')
        confirm_new_password = cleaned_data.get('confirm_new_password')

        if new_password and confirm_new_password:
            if new_password != confirm_new_password:
                self.add_error('confirm_new_password', 'New passwords do not match.')
        return cleaned_data
