from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models
import datetime


class CustomUser(AbstractUser):
    """Custom User model với email login"""
    email = models.EmailField(unique=True)
    phone = models.CharField(
        max_length=20, 
        blank=True,
        validators=[RegexValidator(
            r'^\+?1?\d{9,15}$',
            message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
        )]
    )
    address = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    date_of_birth = models.DateField(null=True, blank=True)
    
    class Meta:
        ordering = ['-date_joined']
    
    def __str__(self):
        return self.email or self.username
    
    def get_full_name(self):
        """Return the first_name plus the last_name, with a space in between."""
        full_name = f"{self.first_name} {self.last_name}"
        return full_name.strip() or self.username
    
    @property
    def age(self):
        """Calculate age from date_of_birth"""
        if self.date_of_birth:
            today = datetime.date.today()
            return today.year - self.date_of_birth.year - (
                (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
            )
        return None
