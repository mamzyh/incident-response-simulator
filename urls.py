from django.urls import path  # Import path function to define URL patterns
from . import views  # Import all views from current app

urlpatterns = [
    path('', views.home, name='home'),  # Home page (public)
    path('incidents/', views.incident_list, name='incident_list'),  # Shows all active incidents
    path('incidents/<int:incident_id>/', views.incident_detail, name='incident_detail'),  # View + respond to a specific incident
    path('incidents/my-responses/', views.my_responses, name='my_responses'),  # Logged-in user's response history
    path('incidents/my-responses/clear/', views.clear_my_responses, name='clear_my_responses'),  # Clear all user responses
    path('ajax/filter-responses/', views.ajax_filter_responses, name='ajax_filter_responses'),  # AJAX filter for severity dropdown
]
