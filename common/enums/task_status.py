
from django.db import models

class TaskStatus(models.TextChoices):
    TODO= "TODO", "Todo"
    DONE= "DONE", "Done"
 