from django.urls import path,include
from .import views
urlpatterns = [
    path('',views.login_page,name='login_page'),
    path('register/',views.register,name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_page, name='logout'),
    path('add/', views.add_note, name='add_note'), 
    path('edit/<int:id>/', views.edit_note, name='edit_note'),
    path('delete/<int:id>/', views.delete_note, name='delete_note'), 
]
