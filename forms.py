from django import forms  
from .models import IncidentResponse  # Import the model to base the form on

# A form that allows users to respond to incidents
class IncidentResponseForm(forms.ModelForm):
    class Meta:
        model = IncidentResponse  # The model this form will interact with
        fields = ['action_taken', 'notes']  # Only show these fields in the form
