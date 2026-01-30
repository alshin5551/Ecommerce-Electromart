from django.contrib.auth import authenticate
from django.shortcuts import render ,redirect

from Adminapp.models import CategoryDb, productsDb
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

from Webapp.models import ContactUsDb


# Create your views here.

def admin_dash(request):
    category=CategoryDb.objects.count()
    product=productsDb.objects.count()
    return render(request,"Dashboard.html",{'category':category,'product':product})

def admin_login_page(request):
    return render(request,"Admin_login.html")

#login function ,checking
def admin_login(request):
    if request.method=="POST":
        uname=request.POST.get('username')
        pswd=request.POST.get('password')

        if User.objects.filter(username__contains=uname).exists():
            data=authenticate(username=uname,password=pswd)

            if data is not None:
                login(request,data)
                request.session['username']=uname
                request.session['password']=pswd
                return redirect(admin_dash)

            else:
                return redirect(admin_login_page)
        else:
            return redirect(admin_login_page)


def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login_page)



#category

def add_category(request):
    return render(request,"Addcategories.html")

def save_category(request):
    if request.method=="POST":
        cat_name=request.POST.get("category_name")
        cat_description=request.POST.get("category_desc")
        cat_image=request.FILES['c_image']

        obj=CategoryDb(c_name=cat_name,c_desc=cat_description,c_image=cat_image)
        obj.save()
        return redirect (add_category)

def edit_category(request,cid):
    category=CategoryDb.objects.get(id=cid)
    return render(request,"Edit_category.html",{'category':category})

def update_category(request,cid):
        if request.method == "POST":

            c_name = request.POST.get("c_name")
            c_desc = request.POST.get("c_desc")

            try:

                img = request.FILES['c_image']
                fs = FileSystemStorage()
                file = fs.save(img.name, img)
            except MultiValueDictKeyError:

                file = CategoryDb.objects.get(id=cid).c_image


        CategoryDb.objects.filter(id=cid).update(
                c_name=c_name,
                c_desc=c_desc,
                c_image=file,
            )

        return redirect(display_category)


def display_category(request):
    category=CategoryDb.objects.all()
    return render(request,"Display Category.html",{'category':category})

def delete_category(request,delete_id):
    data=CategoryDb.objects.get(id=delete_id)
    data.delete()
    return redirect(display_category)

#products
def add_products(request):
    category=CategoryDb.objects.all()
    return render(request,"Addproducts.html",{'category':category})

def save_products(request):
    if request.method=="POST":
        cat_name=request.POST.get("category_id")
        pdt_nm=request.POST.get("product_name")
        price=request.POST.get("price")
        short_desc=request.POST.get("shortdescription")
        desc=request.POST.get("description")
        brand=request.POST.get("brand")
        p_image1=request.FILES['image1']
        p_image2=request.FILES['image2']
        p_image3=request.FILES['image3']

        obj=productsDb(c_name=cat_name,
                       product_name=pdt_nm,
                       price=price,
                       short_desc=short_desc,
                       description=desc,
                       brand=brand,
                       product_image1=p_image1,
                       product_image2=p_image2,
                       product_image3=p_image3)

        obj.save()
        return redirect(add_products)

def edit_product(request,pid):
    product_update=productsDb.objects.get(id=pid)
    categories =CategoryDb.objects.all()
    return render (request,"Edit_product.html",{'product_update':product_update, 'categories':categories})


def update_product(request, pid):
    if request.method == "POST":
        product_name = request.POST.get("product_name")
        price = request.POST.get("price")
        short_desc = request.POST.get("short")
        description = request.POST.get("description")
        brand = request.POST.get("brand")
        c_name = request.POST.get("category_nm")


        try:
            img1 = request.FILES['image1']
            fs = FileSystemStorage()
            file1 = fs.save(img1.name, img1)
        except MultiValueDictKeyError:
            file1 = productsDb.objects.get(id=pid).product_image1


        try:
            img2 = request.FILES['image2']
            fs = FileSystemStorage()
            file2 = fs.save(img2.name, img2)
        except MultiValueDictKeyError:
            file2 = productsDb.objects.get(id=pid).product_image2


        try:
            img3 = request.FILES['image3']
            fs = FileSystemStorage()
            file3 = fs.save(img3.name, img3)
        except MultiValueDictKeyError:
            file3 = productsDb.objects.get(id=pid).product_image3


    productsDb.objects.filter(id=pid).update(
            c_name=c_name,
            product_name=product_name,
            price=price,
            short_desc=short_desc,
            description=description,
            brand=brand,
            product_image1=file1,
            product_image2=file2,
            product_image3=file3,
        )

    return redirect(display_products)

def delete_products(request,pid):
    data=productsDb.objects.get(id=pid)
    data.delete()
    return redirect(display_products)

def display_products(request):
    products=productsDb.objects.all()
    return render(request,"Displayproducts.html",{'products':products})

def display_messsages(request):
    message=ContactUsDb.objects.all()
    return render(request,"Displaymessages.html",{'message':message})





