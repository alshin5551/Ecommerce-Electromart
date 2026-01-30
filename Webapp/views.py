from django.shortcuts import render,redirect
from unicodedata import category

from Adminapp.models import CategoryDb,productsDb
from Webapp.models import User_registrationDb, ContactUsDb


# Create your views here.
def home(request):
    categories=CategoryDb.objects.all()
    return render(request,"home.html",{'categories':categories})

def about_page(request):
    categories=CategoryDb.objects.all()
    return render (request,"About.html",{'categories':categories})

def product_page(request):
    categories=CategoryDb.objects.all()

    product=productsDb.objects.all()
    return render (request,"Allproducts.html",{'product':product,'categories':categories})

def product_filter(request,cat_nm):
    # category=CategoryDb.objects.all()
    products=productsDb.objects.filter(c_name=cat_nm)
    return render(request,"Filtered_products.html",{'products':products,'category':category})

def single_productpage(request,proid):
    single_product=productsDb.objects.get(id=proid)
    return render(request,"Singleproduct.html",{'single_product':single_product})

def contact_page(request):
    categories = CategoryDb.objects.all()
    return render (request,"Contact.html",{'categories':categories})

def save_message(request):
    if request.method=="POST":
        customer_name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        project=request.POST.get('project')
        subject=request.POST.get('subject')
        message=request.POST.get('message')

        obj=ContactUsDb(customer_name=customer_name,email=email,phone=phone,project=project,subject=subject,message=message)
        obj.save()

        return redirect(contact_page)


def sign_inup(request):
    return render (request,"signin_signup.html")

def user_register(request):
    if request.method=="POST":
        name=request.POST.get('username')
        p1=request.POST.get('pass1')
        p2=request.POST.get('pass2')
        email=request.POST.get('email')

        if User_registrationDb.objects.filter(username=name).exists():
            return redirect (sign_inup)
        elif User_registrationDb.objects.filter(email=email).exists():
            return redirect (sign_inup)
        else:
            obj=User_registrationDb(username=name,password=p1,confirm_password=p2,email=email)
            obj.save()
            return redirect(sign_inup)

def loginuser(request):
    if request.method=="POST":
        username=request.POST.get("uname")
        password=request.POST.get("password")
        if User_registrationDb.objects.filter(username=username,password=password).exists():
            request.session['username']=username
            request.session['password']=password
            return redirect(home)
        else:
            return redirect(sign_inup)
    else:
        return redirect(sign_inup)


def userlogout(request):
    del request.session['username']
    del request.session['password']
    return redirect(sign_inup)

def help_page(request):
    return render(request,"Help.html")

def support_page(request):
    return render(request,"Support.html")

def cart(request):
    return render(request,"Cart.html")

def checkout(request):
    return render(request,"Checkout.html")



