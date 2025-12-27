
from django.db import models
class Company(models.Model):
 name=models.CharField(max_length=200)
 job_role=models.CharField(max_length=100)
 package=models.CharField(max_length=50)
 eligibility=models.FloatField()
 def __str__(self): return self.name
