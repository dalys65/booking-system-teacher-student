from django.urls import path
from .import views
from .forms import *

urlpatterns = [
    path('', views.index, name="index"),
    path('register/', views.register, name='register'), 
    path('student_dashboard/', views.index, name='student-dashboard'),
    path('teacher_dashboard/', views.index, name='teacher-dashboard'),
    path('login/',views.LoginView.as_view(template_name="login.html", authentication_form=UserLoginForm), name='login'),
    path('logout/', views.logout_user, name="logout"),
    path('teacherbooking/', views.teacher_booking, name="teacher_booking"),
    path('teachertimetable/', views.teacher_timetable, name="teacher_timetable"),
    path('studenttimetable/', views.student_timetable, name="student_timetable"),
    path('teachertimetable/<int:bid>/', views.booking_individual, name="individual-booking" ),
    path('teachertimetable/<int:bid>/delete/', views.delete_booking, name='delete-booking'),
]
