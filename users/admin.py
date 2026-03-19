from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'college', 'phone', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Student Info', {'fields': ('college', 'phone', 'bio', 'profile_pic')}),
    )
