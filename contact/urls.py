# type: ignore
from django.urls import path
from contact import views

app_name = 'contact'

urlpatterns = [
    path('', views.index, name='index'),  # type: ignore
    path('search/', views.search, name='search'),  # type: ignore

    # CONTACT CRUD
    path('contact/<int:contact_id>/', views.contact,
         name='contact'),  # type: ignore
    path('contact/create/', views.create, name='create'),  # type: ignore
    path('contact/<int:contact_id>/update/', views.update, name='update'),
    path('contact/<int:contact_id>/delete/', views.delete, name='delete'),


    # user
    path('user/create/', views.register, name='register'),  # type: ignore
    path('user/login/', views.login_view, name='login'),  # type: ignore
    path('user/logout/', views.logout_view, name='logout'),  # type: ignore
    path('user/update/', views.user_update, name='user_update'),  # type: ignore


]
