from django.db import models
from django.contrib.auth.models import User
# Create your models here.



class JobApplication(models.Model):

    user = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    null=True,
    blank=True
)
    STATUS_CHOICES = [
        ('Applied', 'Applied'),
        ('Interview', 'Interview'),
        ('Rejected', 'Rejected'),
        ('Selected', 'Selected'),
    ]

    company_name = models.CharField(max_length=100)

    job_title = models.CharField(max_length=100)

    job_url = models.URLField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Applied'
    )

    applied_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.job_title} at {self.company_name}"
