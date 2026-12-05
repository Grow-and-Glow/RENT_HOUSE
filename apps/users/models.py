from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):

    ROLE_CHOICES = [
            ('ADMIN', _("ADMINISTRATEUR")),
            ('COM', _("COMMISSIONNAIRE")),
            ('USER', _("VISITEUR"))
        ]
    
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20, blank=True)
    photo = models.ImageField(upload_to='profils/', blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES,default='USER')

    def __str__(self):
        return f"{self.username} : {self.role}"