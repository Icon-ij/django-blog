from django.shortcuts import render, redirect,get_object_or_404
from .models import BlogPost
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.
def base(request):
  return render(request, 'blog/base.html', {})

@login_required
def bloglist(request):
  blogs = BlogPost.objects.all()
  return render(request, 'blog/bloglist.html', {'blogs': blogs})

@login_required
def blogdetail(request, pk):
  blog = get_object_or_404(BlogPost, id=pk)
  return render(request, 'blog/blogdetail.html', {'blog': blog})

class BlogCreateView(LoginRequiredMixin,CreateView):
  model = BlogPost
  fields = ['title', 'content']
  template_name = 'blog/blogcreate.html'
  success_url = reverse_lazy('bloglist')

class BlogUpdateView(LoginRequiredMixin,UpdateView):
  model = BlogPost
  fields = ['title', 'content']
  template_name = 'blog/blogcreate.html'
  success_url = reverse_lazy('bloglist')

class BlogDeleteView(LoginRequiredMixin, DeleteView):
  model = BlogPost
  template_name = 'blog/blogdelete.html'
  success_url = reverse_lazy('bloglist')