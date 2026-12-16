
from django.db import models
from django.contrib.auth.models import User


# CATEGORY MODEL
class Category(models.Model):

    name = models.CharField(max_length=100, unique=True)

    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']


# ITEM MODEL
class Item(models.Model):

    ITEM_TYPES = [
        ('lost', 'Lost'),
        ('found', 'Found'),
    ]

    STATUS_CHOICES = [
        ('open', 'Open'),
        ('returned', 'Returned'),
    ]

    title = models.CharField(max_length=150)

    item_type = models.CharField(
        max_length=10,
        choices=ITEM_TYPES
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='items'
    )

    description = models.TextField()

    location = models.CharField(max_length=200)

    date = models.DateField()

    contact_name = models.CharField(max_length=100)

    contact_email = models.EmailField()

    image = models.ImageField(
        upload_to='items/',
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='open'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# CONTACT MESSAGE MODEL
class ContactMessage(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    subject = models.CharField(max_length=150)

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject
