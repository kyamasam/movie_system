from django.db import models
from apps.core.models import BaseModel
from django.contrib.auth.models import AbstractUser
class User(AbstractUser,BaseModel):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True, null=True)
    phone_code = models.CharField(max_length=4)
    phone = models.CharField(max_length=10, unique=True)
    otp = models.CharField(max_length=5, blank=True, null=True)
    opt_expires_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class UserProfile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile",null=True, blank=True )
    profile_photo = models.ImageField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    tagline = models.CharField(max_length=255)
    
    def __str__(self):
        if self.user is not None:
            return f"Profile for {self.user.get_full_name()}"
        return ""
    
    
