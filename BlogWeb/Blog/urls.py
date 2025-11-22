from django.urls import path
from .views import *
urlpatterns=[
    path('', Home,name='home'),
    path('create/',CreatePost.as_view(),name='createPost'),
    path('post/',listPost.as_view(),name='listPost'),
    path('post/<int:pk>/detail',postDetails.as_view(),name='post_detail'),
    path('post/<int:pk>/update',updatePost.as_view(),name='update-post'),
    path('post/<int:pk>/delete',deletePost.as_view(),name='delete-post'),
    
]