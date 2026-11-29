from django.db import models
from django.core.validators import MinValueValidator

# Create your models here.

class Types(models.Model):
    name = models.CharField(max_length = 60)

    class Meta:
        verbose_name = "Type"
        verbose_name_plural = "Types"

    def __str__(self):
        return self.name


class Pets(models.Model):
    GENDERS={
        "ML": "Boy",
        "FM": "Girl" ,
        "NL": None
    }
    name = models.CharField(max_length = 100)
    description = models.TextField(blank = True, null = True)
    age = models.DecimalField(max_digits = 3,decimal_places = 1,default = 0, validators = [MinValueValidator(0)], blank = True, null = True)
    months = models.IntegerField(default = 0, validators = [MinValueValidator(0)], blank = True, null = 0)
    gender = models.CharField(max_length = 2, choices = GENDERS, default = "NL")
    type_of_animal = models.ForeignKey(Types, on_delete = models.CASCADE, related_name = 'type')
    img = models.ImageField(upload_to = 'pets_photos/',blank = True, null = True)
    peculiarities = models.CharField(max_length = 30, blank = True, null = True)
    health = models.CharField(max_length = 40, blank = True, null = True)
    health_more = models.CharField(max_length = 100, blank = True, null = True)
    pet_story = models.TextField()

    class Meta:
        verbose_name = "Pet"
        verbose_name_plural = 'Pets'
    

    def __str__(self):
        return self.name


class Telebot(models.Model):
    chat_id = models.CharField(max_length = 40)
    token = models.CharField(max_length = 80)
    message = models.TextField()

    def __str__(self):
        return self.chat_id