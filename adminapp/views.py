from django.shortcuts import render,redirect
from django.contrib import messages
from mainapp.models import *
from .models import *
from userapp.models import *

from decimal import Decimal, InvalidOperation

from django.views.decorators.cache import cache_control



# Create your views here.
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def admindash(request):
    if not 'adminid' in request.session:
        messages.error(request,'You are logged in')
        return redirect ('adminlogin')
    adminid = request.session.get('adminid')
    context = {
        'adminid':adminid,
        'user_count':UserInfo.objects.all().count(),
        'book_count':Book.objects.all().count(),
        'order_count':Order.objects.all().count(),
        'category_count':category.objects.all().count(),
        'total_revenue':0,
        'enquiry_count':Enquiry.objects.all().count(),
    }
    return render(request,'admindash.html',context)

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def adminlogout(request):
    if 'adminid' in request.session:
        del request.session['adminid']
        messages.success(request,"You are logged out")
        return redirect('adminlogin')
    else:
        return redirect('index')
    
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewenq(request):
    if not 'adminid' in request.session:
        messages.error(request,'You are logged in')
        return redirect ('adminlogin')
    adminid = request.session.get('adminid')
    enqs = Enquiry.objects.all()
    return render(request,'viewenq.html',{'enqs':enqs,'adminid':adminid})

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def delenq(request,id):
    if not 'adminid' in request.session:
        messages.error(request,'You are logged in')
        return redirect ('adminlogin')
    enq = Enquiry.objects.get(id=id)
    enq.delete()
    messages.success(request,"Enquiry deleted Successfully")
    return redirect('viewenq')

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def adminchangepwd(request):
    if not 'adminid' in request.session:
        messages.error(request,'You are logged in')
        return redirect ('adminlogin')
    adminid = request.session.get('adminid')
    if request.method=="POST":
        oldpwd=request.POST.get('oldpwd')
        newpwd=request.POST.get('newpwd')
        confirmpwd=request.POST.get('confirmpwd')
        try:
            admin=LoginInfo.objects.get(username = adminid)
            if admin.password !=oldpwd:
                messages.error(request,"Old Password id Incorrect")
                return redirect('adminchangepwd')
            elif newpwd != confirmpwd:
                messages.error(request,"New Password and Confirm Password is Not Same")
                return redirect('adminchangepwd')
            elif admin.password == newpwd:
                messages.error(request,"New Password is same as Old Password")
                return redirect('adminchangepwd')
            else:
                admin.password = newpwd
                admin.save()
                messages.success(request,"Your Password has been changed")
                return redirect('admindash')
        except LoginInfo.DoesNotExist:
            messages.error(request,"Something Went Wrong")
            return redirect('adminlogin')
    return render(request,'adminchangepwd.html', {'adminid':adminid} )

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def addcat(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not logged in")
        return redirect('adminlogin')
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')
        cat = category(name=name,description=description)
        cat.save()
        messages.success(request,"Category Added Successfully")
        return redirect('addcat')
    return render(request,'addcat.html')

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewcat(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not logged in")
        return redirect('adminlogin')
    return render(request,'viewcat.html')

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewbook(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not logged in")
        return redirect('adminlogin')
    books = Book.objects.all()
    return render(request,'viewbook.html',{'books':books})

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def addbook(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not logged in")
        return redirect('adminlogin')
    cats = category.objects.all()
    if request.method=="POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        catid = request.POST.get('category')
        cat = category.objects.get(id=catid)
        description = request.POST.get('description')
        original_price = Decimal(request.POST.get('original_price'))
        price = Decimal(request.POST.get('price'))
        published_date = request.POST.get('published_date')
        language = request.POST.get('language')
        cover_image = request.FILES.get('cover_image')
        stock = request.POST.get('stock')
        book = Book(title=title,author=author,category=cat,description=description,original_price=original_price,price=price,published_date=published_date,language=language,cover_image=cover_image,stock=stock)
        book.save()
        messages.success(request,"New Book is added Successfully")
        return redirect('addbook')
    return render(request,'addbook.html',{'cats':cats})

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def adminorders(request):
    if not 'adminid' in request.session:
        messages.error(request,'You are logged in')
        return redirect ('adminlogin')
    adminid = request.session.get('adminid')
    context = {
        'adminid':adminid,
        'orders':Order.objects.all().order_by('-ordered_at')
    }
    return render(request,'adminorders.html',context)
    
    
 
