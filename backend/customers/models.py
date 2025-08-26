from django.db import models
from django_tenants.models import TenantMixin, DomainMixin


class Clinet(TenantMixin):
    name = models.CharField(max_length=150)
    paid_until = models.DateField()
    on_trial = models.BooleanField()
    created_on = models.DateField(auto_now_add=True)
