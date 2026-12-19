from django.urls import path
from .import views

urlpatterns = [
        path('', views.front_page,name='front_page'),
        path('library/', views.index, name='index'),
        path('toggle/<int:book_id>/', views.toggle_status, name='toggle_status'),
        path('edit/<int:book_id>/', views.edit_book, name='edit_book'),
        path('delete/<int:book_id>/', views.delete_book, name='delete_book'),
]
