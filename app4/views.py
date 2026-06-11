from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
from .models import Note
from django.contrib.auth.decorators import login_required
from django.db.models import Q


@login_required
def dashboard(request):
    notes = Note.objects.filter(user=request.user)

    query = request.GET.get('q')

    if query:
        notes = notes.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    return render(request, "dashboard.html", {"notes": notes})
# Create your views here.
def login_page(request):
    if request.method=='POST':
        a=request.POST.get('name')
        b=request.POST.get('pswd')
        c=authenticate(username=a,password=b)
        if c:
            login(request,c)
            return redirect('dashboard')
        else:
            return redirect('register')
    return render(request,'index.html')

def register(request):
        if request.method=='POST':
            a=request.POST.get('name')
            b=request.POST.get('pswd')
            User.objects.create_user(username=a,password=b)
            return redirect('login_page')
        return render(request,'register.html')


        
def logout_page(request):
    logout(request)
    return redirect('login_page')

@login_required
def add_note(request):
    if request.method == "POST":
        title = request.POST.get("title") 
        content = request.POST.get("content") 
        Note.objects.create(  user=request.user, title=title, content=content ) 
        return redirect("dashboard")

    return render(request, "add_note.html")
@login_required
def delete_note(request, id): 
    note = get_object_or_404(Note, id=id, user=request.user) 
    if request.method == "POST": 
        note.delete() 
        return redirect("dashboard")
    return render(request, "delete_note.html", {"note": note})
@login_required
def edit_note(request, id):
    note = get_object_or_404(Note, id=id, user=request.user)
    if request.method == "POST": 
        note.title = request.POST.get("title") 
        note.content = request.POST.get("content") 
        note.save() 
        return redirect('dashboard')
    return render(request, 'edit_note.html', {'note': note})