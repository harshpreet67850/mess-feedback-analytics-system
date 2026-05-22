from django.db import models

# Create your models here.
class Feedback(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20)
    food_quality = models.IntegerField()   # 1-5 rating
    cleanliness = models.IntegerField()    # 1-5 rating
    staff_behavior = models.IntegerField() # 1-5 rating
    comments = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.roll_no}"
