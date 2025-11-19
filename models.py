from django.db import models

class MenuItem(models.Model):
    """
    Model to represent a menu item with its name, description, image, and price.
    """
    name = models.CharField(max_length=200, verbose_name="Dish Name")  # Dish name
    description = models.TextField(blank=True, verbose_name="Description")  # Optional description of the dish
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Price")  # Price of the dish
    image = models.ImageField(upload_to='menu_images/', blank=True, null=True, verbose_name="Dish Image")  # Optional image of the dish
    available = models.BooleanField(default=True, verbose_name="Available")  # Dish availability status

    class Meta:
        verbose_name = "Menu Item"
        verbose_name_plural = "Menu Items"
        ordering = ['name']  # Orders menu items alphabetically by name

    def __str__(self):
        return f"{self.name} - ₹{self.price}"


class Inquiry(models.Model):
    """
    Model to store user inquiries from the contact form.
    """
    name = models.CharField(max_length=100, verbose_name="User Name")  # Name of the user
    email = models.EmailField(verbose_name="Email Address")  # User's email
    phone = models.CharField(max_length=15, blank=True, verbose_name="Phone Number")  # Optional phone number
    message = models.TextField(verbose_name="Message")  # Inquiry message
    submitted_at = models.DateTimeField(auto_now_add=True, verbose_name="Submitted At")  # Auto-record submission time

    class Meta:
        verbose_name = "Inquiry"
        verbose_name_plural = "Inquiries"
        ordering = ['-submitted_at']  # Orders inquiries by submission time (latest first)

    def __str__(self):
        return f"Inquiry from {self.name} - {self.email}"
