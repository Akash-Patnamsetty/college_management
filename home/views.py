from django.shortcuts import render,redirect,get_object_or_404
from .models import Basic_user,Teacher,Student,Attendance
from django.core.mail import send_mail
from django.conf import settings
from random import randint
from datetime import date
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import make_password,check_password

def home(request):
 if request.method=="POST":
    name=request.POST.get("username")
    password=request.POST.get("password")
    print(name,password)
    if name=="admin@gmail.com" and password=="admin_root":
      return redirect(admin_page)
    else:
      user=Basic_user.objects.get(email=name)
      if user.role=="teacher":
        if user.email==name:
          if check_password(password, user.password):
            return redirect("teach_page", id=user.id)
        else:
          return redirect("home")
        
      elif user.role=="student":
        if user.email==name:
          if check_password(password, user.password):
            
            return redirect("stud_page",id=user.id)
        else:
          return redirect("home")
      else:
        return redirect(register)
 return render(request,"login.html")



def teacher_page(request, id):
    user = Basic_user.objects.get(id=id)
    if user.status == "pending":
        return redirect("pending_page")

    teacher_profile = get_object_or_404(Teacher, user=user)

    stud = Student.objects.filter(user__status="verified").select_related('user')
    stud_id = stud.count()
    
    selected_date_str = request.POST.get('date') or request.GET.get('date') or str(date.today())

    if request.method == "POST":
        selected_date = request.POST.get("date")
        
        for student in stud:
            status_key = f"status_{student.user.id}" 
            status_value = request.POST.get(status_key)
            if status_value:
                Attendance.objects.update_or_create(
                    student=student,
                    attendance_date=selected_date,
                    defaults={
                        'teacher': teacher_profile,
                        'status': status_value
                    }
                )
        return redirect(f"/teach_dash/{id}/?date={selected_date_str}")
    saved_attendances = Attendance.objects.filter(attendance_date=selected_date_str)
    attendance_dict = {str(att.student.user.id): att.status for att in saved_attendances}
    present_count = saved_attendances.filter(status='Present').count()
    absent_late_count = saved_attendances.filter(status__in=['Absent', 'Late']).count()
    
    context = {
        "user": user,
        "teacher": teacher_profile,
        "stud": stud,
        "count_stud": stud_id,
        "selected_date": selected_date_str,
        "attendance_dict": attendance_dict,
        "present_count": present_count,
        "absent_late_count": absent_late_count,
    }
    return render(request, "teach_page.html", context)



def student_page(request,id):
  user = Basic_user.objects.get(id=id)
  if user.status=="pending":
    return redirect(pending_page)
  data=Attendance.objects.filter(student__user=user).order_by('-attendance_date')
  total_days = data.count()
  presents = data.filter(status='Present').count()
  absents = data.filter(status='Absent').count()
  lates = data.filter(status='Late').count()
  attendance_percentage = round((presents / total_days) * 100, 1) if total_days > 0 else 0
  context = {
        "user": user,
        "data": data,
        "total_days": total_days,
        "presents": presents,
        "absents": absents,
        "lates": lates,
        "attendance_percentage": attendance_percentage,
    }

  return render(request,"stud_page.html",context)


def admin_page(request):
  teach = Basic_user.objects.filter(status="pending",role="teacher")
  stud= Basic_user.objects.filter(status="pending",role="student")
  stud_total= Basic_user.objects.filter(role="student").count()
  teach_total = Basic_user.objects.filter(role="teacher").count()  
  teach_count=teach.count()
  stud_count=stud.count()
  
  context={
    "teach":teach,
    "stud":stud,
    "teach_count":teach_count,
    "stud_count":stud_count,
    "stud_total":stud_total,
    "teach_total":teach_total
  }
  return render(request,"adminpage.html",context)

def register(request):
 if request.method=="POST":
  name=request.POST.get("name")
  role=request.POST.get("role")
  email=request.POST.get("email")
  dept_rolenum=request.POST.get("dept_rolenum")
  request.session["name"] = name
  request.session["role"] = role
  request.session["email"] = email
  request.session["dept"] = dept_rolenum
  print(name,role,email,dept_rolenum)
  otp = randint(100000,999999)
  subject = 'Your OTP for verification'
  message = f'Hello {name}, your OTP for verification is: {otp}'
  email_from = settings.EMAIL_HOST_USER
  request.session['otp']=otp
  recipient_list = [email]
  send_mail(subject, message, email_from, recipient_list)
  return redirect("otp_verify")
 return render(request,"register.html")



def otp_page(request):
 if request.method == 'POST':
    otp1 = request.POST.get("otp1")
    otp2 = request.POST.get("otp2")
    otp3 = request.POST.get("otp3")
    otp4 = request.POST.get("otp4")
    otp5 = request.POST.get("otp5")
    otp6 = request.POST.get("otp6")
    otp_entered = otp1 + otp2 + otp3 + otp4 + otp5 + otp6
    print(otp_entered)
    orginal_otp = request.session.get('otp')
    if otp_entered == str(orginal_otp):
      return redirect("set_pass")
    else:
     context={
      "data":"enter correct otp"
      }
     return render(request,"otp.html",context)
 
 return render(request,"otp.html")




def set_pass(request):
 if request.method=="POST":
  pic=request.FILES.get("profile_pic")
  password=request.POST.get("pass")
  hashed_password = make_password(password)
  print(hashed_password)
  Basic_user.objects.create(
            full_name=request.session["name"],
            email=request.session["email"],
            password=hashed_password,
            role=request.session["role"],
            profile_pic=pic,
            status="pending",
             dept_roll=request.session["dept"]
  )
  request.session.flush()
  return redirect("pending_page")
 return render(request,"set_pass.html")


def add_detail(request,id):
  user = get_object_or_404(Basic_user, id=id)
  if user.role == "teacher":
        Teacher.objects.create(
            user=user,
            department=user.dept_roll
        )

  elif user.role == "student":
        Student.objects.create(
            user=user,
            roll_no=user.dept_roll
        )

  user.status = "verified"
  user.save()
  
  return redirect("admin_page")



def pending_page(request):
 return render(request,"pending.html")

def login_page(request):
 pass


def log_out(request):
  return redirect("home")