
from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Comment
from django.contrib.auth.decorators import login_required

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        if request.user.is_authenticated:
            content = request.POST.get('content')
            Comment.objects.create(post=post, author=request.user, content=content)
            return redirect('blog:post_detail', pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})
