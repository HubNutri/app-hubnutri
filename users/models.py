from django.db import models
from django.contrib.auth.models import AbstractBaseUser
import uuid


class StandardFieldsModels(models.Model):
    created_at = models.DateTimeField(
        'date published',
        auto_created=True
    )
    updated_at = models.DateTimeField(
        'date published',
        auto_now_add=True
    )
    deleted_at = models.DateTimeField(
        'date published',
        null=True
    )

    class Meta:
        abstract = True

class User(AbstractBaseUser, StandardFieldsModels):
    class Role(models.TextChoices):
        NUTRITIONIST = 'NUTRITIONIST', 'Nutritionist'
        PATIENT = 'PATIENT', 'Patient'
    
    role = models.CharField(
        max_length=50,
        choices=Role.choices
    )
    phone_nubmer = models.CharField(max_length=11)


class NutritionistProfile(StandardFieldsModels):
    user = models.OneToOneField(
        User,
        on_delete=models.DO_NOTHING
    )
    crn = models.CharField(max_length=20)


class PatientProfile(StandardFieldsModels):
    user = models.OneToOneField(
        User,
        on_delete=models.DO_NOTHING
    )
    NutritionistProfile = models.OneToOneField(
        NutritionistProfile,
        on_delete=models.DO_NOTHING,
        null=True,
        related_name='patients'
    )


class PatientInvitation(StandardFieldsModels):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    patient_email = models.EmailField(unique=True)
    invited_by = models.ForeignKey(
        NutritionistProfile,
        on_delete=models.DO_NOTHING,
        related_name='sent_invitations'
    )
    is_accepted = models.BooleanField(default=False)

    def __str__(self):
        return f'Convite para {self.email} por {self.invited_by.user.name}'
