from django.db import models

# Create your models here.

from django.db import models

class LottoHistory(models.Model):
    selectedNumvers = models.CharField(max_length=100)
    winningNumvers = models.CharField(max_length=100)
    result = models.CharField(max_length=50)
    createdat = models.DateTimeField()

    def __str__(self):
        return f"{self.selectedNumvers} - {self.result}"
