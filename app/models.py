from django.db import models
from django import forms


# Create your models here.
from django.core.validators import RegexValidator      

def check_for_a(value):
    if value.startswith('a'):
        raise forms.ValidationError('starts with a')

class Topic(models.Model):
    topic_name=models.CharField(max_length=100,primary_key=True)
    def __str__(self):
        return self.topic_name

class Webpage(models.Model):
    topic_name=models.ForeignKey(Topic,on_delete=models.CASCADE)
    name=models.CharField(max_length=100,validators=[check_for_a])
    url=models.URLField()
    mobile=models.CharField(max_length=10,validators=[RegexValidator('[6-9]\d{9}')],default=987878899)
    email=models.CharField(default='hello@gmail.com')
    def __str__(self):
        return str(self.name)


class AccessRecord(models.Model):
    name=models.ForeignKey(Webpage,on_delete=models.CASCADE)
    author=models.CharField(max_length=100)
    date=models.DateField()                          