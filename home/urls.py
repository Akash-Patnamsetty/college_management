from django.urls import path 
from . import views
urlpatterns  = [
   path("",views.home,name="home"),
   path("register/",views.register,name="register"),
   path("login/",views.login_page,name="login"),
   path("otp/",views.otp_page,name="otp_verify"),
   path("set_pass/",views.set_pass,name="set_pass"),
   path("pending_page/",views.pending_page,name="pending_page"),
   path("adminpage/",views.admin_page,name="admin_page"),
   path("add_details/<int:id>/",views.add_detail,name="add_teach"),
   path("teach_dash/<int:id>/",views.teacher_page,name="teach_page"),
   path("stud_dash/<int:id>/",views.student_page,name="stud_page"),
   path("logout/",views.log_out,name="logout"),
  
   
]