from django.urls import path
from . import views


urlpatterns = [
    path('', views.index,name='index'),
    path('submit/',views.add_staff,name='add_staff'),
    path('archive/',views.archiveAll,name='archiveAll'),
    path('search/',views.searchName,name='searchName'),
    path('up/',views.update,name='update'),
    path('del/',views.deleteName,name='deleteName'),
]
