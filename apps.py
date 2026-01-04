from django.apps import AppConfig  

# Configuration class for the 'simulator' app
class SimulatorConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'  # Default primary key type for models
    name = 'simulator'  # Name of the app (must match folder name)
