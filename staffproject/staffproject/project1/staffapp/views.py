from django.shortcuts import render
from .models import Staff
# Create your views here.
def index(request):
    return render(request,"mytemplateHTML/index.html")

def add_staff(request):
    if request.method=='POST':
        sid= request.POST['id']
        name=request.POST['name']
        age=int(request.POST['age'])
        phone=int(request.POST['phone'])
        email=request.POST['email']
        dept=request.POST['dept']

        try:
            if age>100:
                raise ValueError("age should be less than 100")
            staff=Staff(sid=sid,name=name,age=age,phone=phone,email=email,dept=dept)
            staff.save()
            return render(request,"mytemplateHTML/staffForm.html",{'obj':staff,'flag':1})
        except Exception as e:
            return render(request,"mytemplateHTML/staffForm.html",{'msg':str(e),'flag':2})
    return render(request,"mytemplateHTML/staffForm.html")


def archiveAll(request):
    staffs=Staff.objects.all()
    return render(request,"mytemplateHTML/archive.html",{'staffs':staffs})

def searchName(request):
    if request.method=="POST":
        name=request.POST.get('name')
        dept=request.POST.get('dept')
        try:
            s=Staff.objects.filter(name=name,dept=dept).first()
            return render(request,"mytemplateHTML/search.html",{'staff':s,'msg':"found"})
        except Staff.DoesNotExist:
            return render(request,"mytemplateHTML/search.html",{'msg':"not found"})
    return render(request,"mytemplateHTML/search.html")

def update(request):
    if request.method == "POST":
        name = request.POST['name']
        p = request.POST['phone']
        em = request.POST['email']
        try:
            staff = Staff.objects.filter(name=name).first()
            staff.phone = p
            staff.email = em
            staff.save()
            return render(request, "mytemplateHTML/update.html", {'staff': staff, 'msg': "Staff updated successfully."})
        except Staff.DoesNotExist:
            return render(request, "mytemplateHTML/update.html", {'msg': "Staff not found."})
    return render(request, "mytemplateHTML/update.html")

def deleteName(request):
    if request.method=="POST":
        try:
            name=request.POST['name']
            Staff.objects.filter(name=name).delete()
            return render(request,"mytemplateHTML/delete.html",{'msg':"deleted"+name})
        except Staff.DoesNotExist:
            return render(request,"mytemplateHTML/delete.html",{'msg':"does not exist"})
    return  render(request,"mytemplateHTML/delete.html")
            
            
        


