from django.db import models
from django.core.validators import MinValueValidators

# Create your models here.
class Genders(models.Model):
    GENDERS={
        "ML": "Boy",
        "FM": "Girl" ,
        "NL": None,
    }


class Pets(models.Model):
    name = models.CharField(max_length = 100)
    description = models.TextField(blank = True, null = True)
    age = models.IntegerField(default = 0, validators = [MinValueValidators(0)])
    gender = models.CharField(max_length = 2, chaoices = GENDERS, default = "NL")