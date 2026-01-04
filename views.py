from django.shortcuts import render, get_object_or_404, redirect  # Rendering pages and redirects
from django.contrib.auth.decorators import login_required  # Restrict views to logged-in users
from django.contrib import messages  # Show success/error messages to users
from django.http import HttpResponse  # To return HTML in AJAX views
from django.template.loader import render_to_string  # Render partial templates
from .models import Incident, IncidentResponse  # Import models
from .forms import IncidentResponseForm  # Import the form for incident responses

# Home page view (accessible by everyone)
def home(request):
    return render(request, 'simulator/home.html')  # Load the home.html template

# View to list active incidents (requires login)
@login_required
def incident_list(request):
    incidents = Incident.objects.filter(is_active=True).order_by('-timestamp')  # Get all active incidents ordered by newest
    return render(request, 'simulator/incident_list.html', {'incidents': incidents})  # Render with context

# View to show details of one incident and allow user to submit a response
@login_required
def incident_detail(request, incident_id):
    incident = get_object_or_404(Incident, id=incident_id)  # Get incident or show 404

    if request.method == 'POST':
        form = IncidentResponseForm(request.POST)  # Bind form to POST data
        if form.is_valid():  # If form is valid, save the response
            response = form.save(commit=False)  # Don't commit to DB yet
            response.user = request.user  # Attach current user to the response
            response.incident = incident  # Link response to current incident
            response.save()  # Now save to database
            messages.success(request, "Your response has been submitted.")  # Show success message
            return redirect('incident_list')  # Redirect to incident list
        else:
            messages.error(request, "There was an error with your submission. Please check the form.")  # Show error
    else:
        form = IncidentResponseForm()  # If GET request, show empty form

    # Render detail page with form and incident
    return render(request, 'simulator/incident_detail.html', {
        'incident': incident,
        'form': form
    })

# View to show all responses submitted by the logged-in user
@login_required
def my_responses(request):
    responses = IncidentResponse.objects.filter(user=request.user).select_related('incident').order_by('-responded_at')  # Get user’s responses
    return render(request, 'simulator/my_responses.html', {'responses': responses})  # Render with responses

# View to clear (delete) all of the current user's responses
@login_required
def clear_my_responses(request):
    if request.method == 'POST':  # Only allow POST requests for this action
        IncidentResponse.objects.filter(user=request.user).delete()  # Delete all responses by this user
        messages.success(request, "Your responses have been cleared.")  # Success message
        return redirect('my_responses')  # Redirect to responses page

# ---------------------------

# ---------------------------
@login_required
def ajax_filter_responses(request):
    severity = request.GET.get('severity')  # Get severity from query parameter
    responses = IncidentResponse.objects.filter(user=request.user).select_related('incident')  # Base queryset

    if severity:  # If a filter is applied
        responses = responses.filter(incident__severity=severity)  # Filter by severity level

    html = render_to_string('simulator/partials/response_list.html', {'responses': responses})  # Render partial template
    return HttpResponse(html)  # Return just the HTML for that section
