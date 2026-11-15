from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('CyberLab Profile', {'fields': ('role', 'university', 'bio')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('CyberLab Profile', {
            'classes': ('wide',),
            'fields': ('role', 'university', 'bio'),
        }),
    )
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'university', 'is_staff', 'is_active']
    list_filter = ['role', 'is_staff', 'is_superuser', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name', 'university']
