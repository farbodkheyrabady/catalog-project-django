from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Post
def index(request):
    post = Post.objects.all().order_by('-date')
    page = request.GET.get('page')
    if request.method == "POST":
        if request.POST.get("q"):
            query = request.POST.get("q")
            post = Post.objects.filter(title__icontains=query)
        elif request.POST.get("page"):
            page = request.POST.get("page")
    paginator = Paginator(post, 1)
    post = paginator.get_page(page)
    return render(request, 'post/index.html', {'post': post})
def detail(request, post_id):
    post_det = Post.objects.get(id=post_id)
    post = Post.objects.all().order_by('-date')[:8]
    return render(request,'post/photo-detail.html',{'post': post, 'post_det': post_det})
