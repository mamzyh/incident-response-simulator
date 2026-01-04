from django.contrib import admin 
from .models import Incident, IncidentResponse  # Import the models to be registered in admin

# Register the Incident model to apear in the Django admin
@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):
    list_display = ('title', 'severity', 'timestamp', 'is_active')  # Columns shown in the incident list
    list_filter = ('severity', 'is_active')  # Sidebar filters for severity and status
    search_fields = ('title', 'description')  # Enables admin search for title and description

# Register the IncidentResponse model to appear in the Django admin
@admin.register(IncidentResponse)
class IncidentResponseAdmin(admin.ModelAdmin):
    list_display = ('user', 'incident', 'action_taken', 'responded_at')  # Columns shown in the response list
    list_filter = ('action_taken',)  # Sidebar filter for response types
    search_fields = ('user__username', 'incident__title', 'notes')  # Enables search for username, title, and notes
