from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Delivery info', {'fields': ('phone', 'address')}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'phone')


admin.site.register(User, UserAdmin)
