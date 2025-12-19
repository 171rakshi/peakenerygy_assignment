from django.db import models

class Device(models.Model):
    name = models.CharField(max_length=100, unique=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    
    def __str__(self):
        return self.name

class Reading(models.Model):
    STATUS_CHOICES = [
        ('OK', 'OK'),
        ('OFFLINE', 'OFFLINE'),
        ('ERROR', 'ERROR'),
        ]
    device = models.ForeignKey(Device, on_delete=models.CASCADE,related_name='readings')
    timestamp = models.DateTimeField(auto_now_add=True)
    power = models.FloatField()
    status = models.CharField(max_length=20,choices=STATUS_CHOICES)


    # def _str_(self):
    #        return f"{self.device.name} - {self.timestamp} "
