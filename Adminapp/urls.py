from django.urls import path
from Adminapp import views

urlpatterns=[
    path('admin_dash/',views.admin_dash,name="admin_dash"),
    path('add_category/',views.add_category,name="add_category"),
    path('save_category/',views.save_category,name="save_category"),
    path('edit_category/<int:cid>/',views.edit_category,name="edit_category"),
    path('update_category/<int:cid>/',views.update_category,name="update_category"),
    path('display_category/',views.display_category,name="display_category"),
    path('delete_category/<int:delete_id>/',views.delete_category,name="delete_category"),

    #products
    path('add_products/', views.add_products, name="add_products"),
    path('save_products/', views.save_products, name="save_products"),
    path('edit_products/<int:pid>/', views.edit_product, name="edit_products"),
    path('update_products/<int:pid>/', views.update_product, name="update_products"),
    path('delete_products/<int:pid>/', views.delete_products, name="delete_products"),
    path('display_products/', views.display_products, name="display_products"),

    #admin
    path('admin_login_page/',views.admin_login_page,name="admin_login_page"),
    path('admin_login/',views.admin_login,name="admin_login"),
    path('admin_logout/',views.admin_logout,name="admin_logout"),
    path('display_message/',views.display_messsages,name="display_message"),

]