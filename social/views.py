from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, PostForm
from .models import Post, User, Like, Comment

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('feed')
    else:
        form = CustomUserCreationForm()
    return render(request, 'social/signup.html', {'form': form})
@login_required
def feed(request):
    user = request.user
    following_users = user.following.all()
    posts = Post.objects.filter(author__in=following_users) | Post.objects.filter(author=user)
    posts = posts.distinct().order_by('-created_at')

    # Naya Code: Baqi sab users ko dhoond kar lao (apne aap ko chhor kar)
    suggested_users = User.objects.exclude(id=user.id)

    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.author = request.user
            new_post.save()
            return redirect('feed')
    else:
        form = PostForm()

    return render(request, 'social/feed.html', {'posts': posts, 'form': form, 'suggested_users': suggested_users})

    return render(request, 'social/feed.html', {'posts': posts, 'form': form})

@login_required
def profile(request, username):
    user_profile = get_object_or_404(User, username=username)
    posts = user_profile.posts.all().order_by('-created_at')
    is_following = request.user.following.filter(id=user_profile.id).exists()
    return render(request, 'social/profile.html', {'user_profile': user_profile, 'posts': posts, 'is_following': is_following})

@login_required
def follow_user(request, username):
    user_to_follow = get_object_or_404(User, username=username)
    if request.user != user_to_follow:
        if request.user.following.filter(id=user_to_follow.id).exists():
            request.user.following.remove(user_to_follow) # Unfollow
        else:
            request.user.following.add(user_to_follow) # Follow
    return redirect('profile', username=username)

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete() # Agar pehle se like kiya tha toh Unlike kar do
    return redirect(request.META.get('HTTP_REFERER', 'feed'))

@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Comment.objects.create(post=post, author=request.user, content=content)
    return redirect(request.META.get('HTTP_REFERER', 'feed'))



