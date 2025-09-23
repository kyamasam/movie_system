from django.contrib import admin
from .models import User, UserProfile

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "phone_code", "phone", "created_at")
    search_fields = ("first_name", "last_name", "phone")
    
    list_filter = ("created_at","phone_code")
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('email', 'first_name', 'last_name','phone_code','phone',)
        }),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Important dates', {
            'fields': ('last_login', 'date_joined'),
            'classes': ('collapse',)
        }),
    )
    
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'profile_photo', 'bio', 'tagline',)
    
