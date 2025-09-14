from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from django.contrib import messages
from .forms import AppointmentForm
from django.contrib import messages

def home_view(request):
    return render(request, 'home.html')

def admin_view(request):
    return render(request, 'admin.html')

def register_view(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        phone = request.POST.get("phone", "").strip()
        password = request.POST.get("password", "").strip()
        password2 = request.POST.get("password2", "").strip()

        if not name or not phone or not password or not password2:
            messages.error(request, "Barcha maydonlarni to'ldiring!")
            return redirect("register")

        if password != password2:
            messages.error(request, "Parollar mos emas!")
            return redirect("register")

        if User.objects.filter(username=phone).exists():
            messages.error(request, "Bu telefon raqam ro'yxatdan o'tgan.")
            return redirect("register")

        parts = name.split(" ", 1)
        first_name = parts[0]
        last_name = parts[1] if len(parts) > 1 else ""

        user = User.objects.create_user(
            username=phone,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        login(request, user)
        return redirect("home")

    return render(request, "register.html")

def login_view(request):
    if request.method == "POST":
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        user = authenticate(request, username=phone, password=password)
        if user:
            login(request, user)
            return redirect("home")  # ✅ nom bo‘yicha redirect qilish
        messages.error(request, "Telefon yoki parol noto'g'ri.")
    return render(request, "login.html")


def appointment_view(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Yozilish muvaffaqiyatli saqlandi!")
            return redirect("home")  # Asosiy sahifaga qaytish
        else:
            messages.error(request, "❌ Ma'lumotni to‘g‘ri kiriting.")
    else:
        form = AppointmentForm()

    return render(request, "booking.html", {"form": form})
