from django.db import models


class Machine(models.Model):
    machine_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    production_line = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.machine_id} - {self.name}"


class ProductionRecord(models.Model):
    date = models.DateField()
    product_name = models.CharField(max_length=100)
    production_line = models.CharField(max_length=50)
    units_produced = models.PositiveIntegerField()
    defective_units = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.product_name} - {self.date}"


class DowntimeRecord(models.Model):
    machine = models.ForeignKey(
        Machine,
        on_delete=models.CASCADE,
        related_name="downtime_records",
    )
    date = models.DateField()
    downtime_hours = models.DecimalField(
        max_digits=6,
        decimal_places=2,
    )
    reason = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.machine.machine_id} - {self.downtime_hours} hours"