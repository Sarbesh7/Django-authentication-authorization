from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login ,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.contrib.auth.models import User
from .forms import RegisterForm
# new
from django.contrib.auth.mixins import UserPassesTestMixin




def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")

            user = User.objects.create_user(
                username=username,
                password=password
            )
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})





def login_view(request):
    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.is_staff:
                return redirect('staff_dashboard')

            next_url = request.POST.get('next') or request.GET.get('next')
            return redirect(next_url or 'home')

        else:
            error = "Invalid credentials"

    return render(request, 'accounts/login.html', {
        'error': error,
        'next': request.GET.get('next', '')
    })



     

def logout_view(request):
    if request.method=="POST":
        logout(request)
        return redirect('login')
    else:
        return redirect('home')
    
# home
# using decorators
@login_required
def staff_dashboard(request):
    if not request.user.is_staff:
        return redirect('home')
    return render(request, 'admins/staff_dashboard.html')


@login_required
def home_view(request):
    return render(request ,'auth1_app/home.html')


# protected view

class ProtectedView(LoginRequiredMixin,View):
    login_url='/login/'
    # 'next'>> to   redirect  url
    redirect_field_name = 'redirect_to'
    
    def get(self,request):
        return render(request, 'registration/protected.html')


class StaffOnlyView(LoginRequiredMixin, UserPassesTestMixin, View):
    login_url = '/login/'

    def test_func(self):
        return self.request.user.is_staff

    def get(self, request):
        return render(request, 'auth1_app/staff_dashboard.html')