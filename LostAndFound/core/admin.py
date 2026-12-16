
from django.contrib import admin
from .models import Item, ContactMessage, Category


# CATEGORY ADMIN
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'description',
    )

    search_fields = (
        'name',
    )


# ITEM ADMIN
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'item_type',
        'category',
        'location',
        'date',
        'status',
        'user'
    )

    search_fields = (
        'title',
        'category__name',
        'location'
    )

    list_filter = (
        'item_type',
        'status',
        'category'
    )


# CONTACT MESSAGE ADMIN
@admin.register(ContactMessage)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'subject',
        'created_at'
    )

    search_fields = (
        'name',
        'email',
        'subject'
    )
