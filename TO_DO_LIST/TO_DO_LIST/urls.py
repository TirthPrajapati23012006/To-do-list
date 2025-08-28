from django.contrib import admin
from django.urls import path
from list import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Home, name="home"),
    path('signup/', views.Signup, name="signup"),
    path('login/', views.Login, name="login"),   # 👈 This is important
    path('logout/', views.Logout, name="logout"),
    path('contact/', views.Contact, name="contact"),
    path("tasks/", views.task_list, name="task_list"),
    path("tasks/add/", views.add_task, name="add_task"),
    path("tasks/complete/<int:task_id>/", views.complete_task, name="complete_task"),
    path("tasks/delete/<int:task_id>/", views.delete_task, name="delete_task"),
]
