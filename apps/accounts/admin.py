# from django.contrib import admin

# # Register your models here.
# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin
# from .models import User, StudentProfile, EmployeeProfile
# class CustomUserAdmin(UserAdmin):
# model = User
# list_display = ('username', 'first_name', 'last_name', 'role', 'phone', 'is_staff')
# list_filter = ('role', 'is_staff', 'is_superuser', 'groups')
# search_fields = ('username', 'first_name', 'last_name', 'phone')
# fieldsets = UserAdmin.fieldsets + (
# (None, {'fields': ('role', 'phone')}),
# )
# add_fieldsets = UserAdmin.add_fieldsets + (
# (None, {'fields': ('role', 'phone')}),
# )
# admin.site.register(User, CustomUserAdmin)
# admin.site.register(StudentProfile)
# admin.site.register(EmployeeProfile)


from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, StudentProfile, EmployeeProfile

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('username', 'first_name', 'last_name', 'role', 'phone', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser', 'groups')
    search_fields = ('username', 'first_name', 'last_name', 'phone')
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('role', 'phone')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('role', 'phone')}),
    )

admin.site.register(User, CustomUserAdmin)
admin.site.register(StudentProfile)
admin.site.register(EmployeeProfile)
