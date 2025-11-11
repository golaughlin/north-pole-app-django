from django.contrib import admin
from .models import Child, Status

class ChildAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'hometown', 'is_nice']
    
    
class StatusAdmin(admin.ModelAdmin):
    list_display = ['changed_at', 'child', 'previous_status', 'new_status']


admin.site.register(Child, ChildAdmin)
admin.site.register(Status, StatusAdmin)