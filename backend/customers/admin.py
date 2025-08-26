from django.contrib import admin
from .models import Clinet
from django_tenants.admin import TenantAdminMixin


@admin.register(Clinet)
class ClinetAdmin(TenantAdminMixin, admin.ModelAdmin):
    list_display = ("name", "paid_until")
