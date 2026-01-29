from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class TimeSlot(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    start_time = models.TimeField()
    end_time = models.TimeField()
    max_capacity = models.IntegerField()



class Token(models.Model):

    SOURCE_CHOICES = (
        ('online', 'Online'),
        ('walkin', 'Walk-in'),
        ('paid', 'Paid'),
        ('followup', 'Follow-up'),
        ('emergency', 'Emergency'),
    )

    STATUS_CHOICES = (
        ('active', 'Active'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    )

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    time_slot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE)
    patient_name = models.CharField(max_length=100)
    token_number = models.IntegerField()
    source_type = models.CharField(max_length=20, choices=SOURCE_CHOICES)
    priority = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

