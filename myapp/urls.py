from django.urls import path    
from myapp import views 

urlpatterns =[
    # Authentication routes
    path("login", views.login_view, name='login'),
    path("register", views.register_view, name='register'),
    path("logout", views.logout_view, name='logout'),
    
    # Home - redirect to students
    path("", views.index, name='index'),
    
    # Student management routes
    path("students", views.student_list, name='student_list'),
    path("student/<int:id>", views.student_detail, name='student_detail'),
    path("student/add", views.add_student, name="add_student"),
    path("student/edit/<int:id>", views.update_student, name="update_student"),
    path("student/delete/<int:id>", views.delete_student, name="delete_student")
]
