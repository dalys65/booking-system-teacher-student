from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import CreateView
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import * 
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect

def index(request):
        user = request.user
        if user.is_anonymous: 
            #if user isnt logged in  
            return render(request, 'index.html')
        
        elif user.is_superuser:
            return render(request, 'index.html')
        
        elif user.user_type == 'student':
                # user is student
            return render(request, 'student_dashboard.html')
        
        elif user.user_type == 'teacher':
            # user is teachet 
            return render(request, 'teacher_dashboard.html')
        else:
            # not logged in at all 
            # either show generic landing page 
            # or redirect to login 
            return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            if user.user_type == 'teacher':
                return render(request, 'teacher_dashboard.html')
            elif user.user_type == 'student':
                return render(request,'student_dashboard.html')
            else:
                return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form})


class UserLoginView(LoginView):
    template_name='login.html'


def logout_user(request):
    logout(request)
    return redirect("/")


@login_required
def teacher_booking(request):
    user = request.user
    if user.user_type == 'teacher':
        if request.method == 'POST':
            # the user has pressed "submit" and is sending us data to store
            form = TeacherBookingForm(request.POST)
            if form.is_valid():
                # if the form is valid
                booking = form.save(commit=False)
                booking.user_id = user
                booking.save()
                return redirect('/teachertimetable')# does not exist yet
            else:
                return render(request, 'teacher_booking.html', {'form': form})
        else:
            # if the user is trying to view the form
            form = TeacherBookingForm()
            return render(request, 'teacher_booking.html', {'form': form})
    
    else:
        return render(request, 'student_dashboard.html')


@login_required
def teacher_timetable(request):
    user = request.user
    if user.user_type == 'teacher':
        booking = Booking.objects.filter(user_id=user).order_by('date')
        return render(request, 'teacher_booked.html', {'booking':booking})
    
    else:
        return render(request, 'student_dashboard.html')

@login_required
def student_timetable(request):
    user = request.user
    bookings = Booking.objects.filter(cohort=user.cohort).order_by('date', 'start_time')
    return render(request, 'student_booked.html', {'bookings':bookings})


def booking_individual(request, bid):
    booking = Booking.objects.get(id=bid)
    return render(request, 'individual_booking.html', {'booking': booking})


@login_required
def delete_booking(request, bid):
    activity = get_object_or_404(Booking, id=bid)
    booking.delete()
    messages.success(request, "Booking successfully removed.")
    return redirect('teacher_timetable')