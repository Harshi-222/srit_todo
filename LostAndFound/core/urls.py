from django.urls import path
from . import views


urlpatterns = [

    path('', views.home, name='home'),

    path('browse/', views.browse, name='browse'),

    path('post/', views.post_item, name='post_item'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('edit/<int:id>/', views.edit_item, name='edit_item'),

    path('delete/<int:id>/', views.delete_item, name='delete_item'),

    path('contact/', views.contact, name='contact'),

    path('signup/', views.signup, name='signup'),

]
