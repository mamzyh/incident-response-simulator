from django.db import models 
from django.contrib.auth.models import User  # Import built-in User model for authentication

# Model to represent a security incident
class Incident(models.Model):
    SEVERITY_CHOICES = [  # Choices for how severe the incident is
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Critical', 'Critical'),
    ]

    title = models.CharField(max_length=200)  # Short title for the incident
    description = models.TextField()  # Detailed info about the incident
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES)  # Dropdown with severity options
    timestamp = models.DateTimeField(auto_now_add=True)  # Auto-set date/time when created
    is_active = models.BooleanField(default=True)  # Flag for whether the incident is open or resolved

    def __str__(self):
        return f"{self.title} ({self.severity})"  # How this object appears in admin and debug

# Model for storing how a user responded to an incident
class IncidentResponse(models.Model):
    RESPONSE_ACTIONS = [  # Dropdown options for user actions
        ('Investigate', 'Investigate'),
        ('Escalate', 'Escalate'),
        ('Contain', 'Contain'),
        ('Ignore', 'Ignore'),
        ('Patch Vulnerability', 'Patch Vulnerability'),
        ('Alert Team', 'Alert Team'),
        ('Quarantine Device', 'Quarantine Device'),
        ('Run Antivirus', 'Run Antivirus'),
        ('Notify Users', 'Notify Users'),
        ('Shut Down System', 'Shut Down System'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)  # Link to the user who responded
    incident = models.ForeignKey(Incident, on_delete=models.CASCADE)  # Link to the related incident
    action_taken = models.CharField(  # Dropdown for action taken, with default
        max_length=50,
        choices=RESPONSE_ACTIONS,
        default='Investigate'
    )
    notes = models.TextField(blank=True)  # Optional free text for extra info
    responded_at = models.DateTimeField(auto_now_add=True)  # Auto-set when the response was made

    def __str__(self):
        return f"{self.user.username} - {self.incident.title} - {self.action_taken}"  # Display string
