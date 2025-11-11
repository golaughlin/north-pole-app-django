from django.db import models

class Child(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    hometown = models.CharField(max_length=150)
    is_nice = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.last_name}, {self.first_name}"


class Status(models.Model):
    child = models.ForeignKey(Child, on_delete=models.CASCADE)
    previous_status = models.BooleanField(null=True)
    new_status = models.BooleanField()
    changed_by = models.CharField(max_length=100, default='Santa')
    reason = models.TextField()
    changed_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.new_status}: {self.reason}"
