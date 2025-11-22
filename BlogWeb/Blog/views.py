from django.shortcuts import render
from .models import *
from django.views.generic import CreateView,DetailView,UpdateView,ListView,DeleteView
from django.urls import reverse_lazy
from Blog.models import *

# Create your views here.
def Home(request):
    return render(request,'Blog/index.html')
class CreatePost(CreateView):
    model=blogPost
    fields=['title','content']
    template_name='Blog/create_post.html'
    success_url=reverse_lazy('home')
class listPost(ListView):
    model=blogPost
    context_object_name='posts'
    template_name='Blog/listpost.html'
class postDetails(DetailView):
    model=blogPost
    context_object_name='pt'
    template_name='Blog/post_detail.html'
class updatePost(UpdateView):
    model=blogPost
    fields=['title','content']
    template_name='Blog/create_post.html'
    success_url=reverse_lazy('listPost')
class deletePost(DeleteView):
    model=blogPost
    template_name='Blog/delete-post.html'
    context_object_name='del'
    success_url=reverse_lazy('listPost')

