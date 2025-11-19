from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from django.http import HttpResponse  # Added HttpResponse import
from .models import MenuItem, Inquiry  # Import the Inquiry model


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def services(request):
    return render(request, 'services.html')


from django.shortcuts import render
from django.core.mail import send_mail, EmailMessage
from django.conf import settings
from django.http import HttpResponse
from .models import MenuItem, Inquiry
import logging

# Create a logger to log errors
logger = logging.getLogger(__name__)

def contact(request):
    if request.method == "POST":
        user_email = request.POST.get('email')  # New email input
        inquiry_message = request.POST.get('inquiry')  # Inquiry field

        if user_email and inquiry_message:
            try:
                # Save inquiry to the database
                inquiry_obj = Inquiry(email=user_email, message=inquiry_message)
                inquiry_obj.save()

                # Send email using the custom function
                send_inquiry_email(user_email, 'New Inquiry from Lakshmi Tiffins', inquiry_message)

                return render(request, 'contact.html', {'message': "Inquiry sent successfully!"})
            except Exception as e:
                # Print the error to the terminal
                print(f"Email sending error: {e}")
                # Log the error using Django's logger
                logger.error(f"Email sending failed: {e}")
                # Display error message on the template
                return render(request, 'contact.html', {'error': f"Error occurred: {e}"})
        else:
            return render(request, 'contact.html', {'error': "Please fill out all fields."})

    return render(request, 'contact.html')

# The send_inquiry_email function
def send_inquiry_email(user_email, subject, message):
    email = EmailMessage(
        subject=subject,  # Email subject
        body=message,  # Email body content
        from_email=settings.DEFAULT_FROM_EMAIL,  # Your email (trusted sender)
        to=['akshay03112004@gmail.com'],  # Your email to receive the inquiry
        reply_to=[user_email],  # User's email for replies
    )
    email.send(fail_silently=False)


def menu(request):
    # Pass menu items if needed in the future
    return render(request, 'menu.html')
