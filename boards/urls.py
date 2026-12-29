from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns=[
    path('register/',views.register,name='register'),
    path('login/',auth_views.LoginView.as_view(),name='login'),
    path('logout/',auth_views.LogoutView.as_view(),name='logout'),

    path('',views.dashboard,name='dashboard'),
    path('project/<int:pk>/',views.project_board,name='project_board'),
    # path('project/<int:project_id>/add-member/', views.add_member, name='add_member'),
    path('task/<int:task_id>/', views.task_detail, name='task_detail'),
    path('task/<int:task_id>/status/<str:status>/', views.update_task_status, name='update_task_status'),
]