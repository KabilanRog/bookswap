from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('books/', views.book_list_view, name='book_list'),
    path('books/add/', views.add_book_view, name='add_book'),
    path('books/<int:pk>/', views.book_detail_view, name='book_detail'),
    path('books/<int:pk>/edit/', views.edit_book_view, name='edit_book'),
    path('books/<int:pk>/delete/', views.delete_book_view, name='delete_book'),
    path('books/<int:pk>/sold/', views.mark_sold_view, name='mark_sold'),
    path('books/<int:pk>/wishlist/', views.toggle_wishlist_view, name='toggle_wishlist'),
    path('wishlist/', views.wishlist_view, name='wishlist'),
    path('inbox/', views.inbox_view, name='inbox'),
    path('category/<str:category>/', views.category_view, name='category'),
]
