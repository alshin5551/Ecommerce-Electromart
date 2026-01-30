from django.urls import path
from Webapp import views

urlpatterns=[

    # path('home/',views.home,name="home"),
    #for direct displaying homepage when run the project
    path('',views.home,name="home"),
    path('aboutpage/',views.about_page,name="aboutpage"),
    path('allproductpage/',views.product_page,name="allproductpage"),
    path('productfilter/<cat_nm>/',views.product_filter,name="productfilter"),
    path('singleproduct/<int:proid>/',views.single_productpage,name="singleproduct"),
    path('contactpage/',views.contact_page,name="contactpage"),
    path('savemessage/',views.save_message,name="savemessage"),

    path('signin/',views.sign_inup,name="signin"),
    path('save_user',views.user_register,name="save_user"),
    path('login_user',views.loginuser,name="login_user"),
    path('userlogout',views.userlogout,name="userlogout"),
    path('helppage/',views.help_page,name="helppage"),
    path('supportpage/',views.support_page,name="supportpage"),
    path('cart/',views.cart,name="cart"),
    path('checkout/',views.checkout,name="checkout"),
]