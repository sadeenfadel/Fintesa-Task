from django.db import models
from django.contrib.auth.models import AbstractUser

# Role Model
class Role(models.Model):
    name = models.CharField(max_length=20)  # e.g., user, admin
    permissions = models.ManyToManyField('Permission', blank=True)

    def __str__(self):
        return self.name

# Permission Model
class Permission(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

# Custom User Model
class User(AbstractUser):
    email = models.EmailField(unique=True)
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True)
    
    REQUIRED_FIELDS = ['email', 'role']

    def save(self, *args, **kwargs):
        if not self.role:
            self.role = Role.objects.get_or_create(name='user')[0]
        super().save(*args, **kwargs)

