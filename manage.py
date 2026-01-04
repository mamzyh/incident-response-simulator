"""Django's command-line utility for administrative tasks."""
import os  # For setting environment variables
import sys  # For accessing command-line arguments


def main():
    """Run administrative tasks."""
    # Set the default Django settings module for this project
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'irs_project.settings')
    try:
        # Try importing the main command-line utility
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # give error if Django isn't installed or active
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # Run the command-line tool with the  arguments
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()  # Entry point of the script
