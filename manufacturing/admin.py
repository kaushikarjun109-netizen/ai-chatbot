from django.contrib import admin
from .models import Machine, ProductionRecord, DowntimeRecord

admin.site.register(Machine)
admin.site.register(ProductionRecord)
admin.site.register(DowntimeRecord)
