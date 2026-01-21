from django.urls import path

from . import views

urlpatterns = [
    path('',views.ListView.as_view(), name='index'),
    path('details/<int:pk>',views.DetailView.as_view(), name='details'),
    path('create/',views.CreateVIew.as_view(), name='create'),
    path('update/<int:pk>',views.UpdateView.as_view(), name='update'),
    path('delete/<int:pk>',views.DeleteVIew.as_view(), name='delete')
]