from django.contrib import admin
from .models import Task
 
#  Using TaskAdmin class you can add functionality to Admin dashboard
class TaskAdmin(admin.ModelAdmin):
    list_display = ('task', 'is_completed','updated_at')
    search_fields = ('task',)

admin.site.register(Task, TaskAdmin)

