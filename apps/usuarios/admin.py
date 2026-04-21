from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario
@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Perfil TechFix", {"fields": ("perfil",)}),)
    list_display = ["username", "email", "perfil", "is_active"]
