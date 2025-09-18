from django.db import models
from apps.core.models import BaseModel

class User(BaseModel):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True, null=True)
    phone_code = models.CharField(max_length=4)
    phone = models.CharField(max_length=10, unique=True)
    location = models.CharField(max_length=10, blank=True, null=True)
    village = models.CharField(max_length=10, blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
