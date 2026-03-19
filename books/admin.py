from django.contrib import admin
from .models import Book, Wishlist, Message

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'seller', 'price', 'condition', 'category', 'is_sold', 'is_active', 'created_at']
    list_filter = ['condition', 'category', 'is_sold', 'is_active']
    search_fields = ['title', 'author', 'isbn']
    list_editable = ['is_sold', 'is_active']

@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['user', 'book', 'added_at']

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['sender', 'receiver', 'book', 'is_read', 'created_at']
    list_filter = ['is_read']
