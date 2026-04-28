from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<int:pk>/', views.post_detail, name='post-detail'),
    path('post/new/', views.post_create, name='post-create'),
    path('post/<int:pk>/update/', views.post_update, name='post-update'),
    path('post/<int:pk>/delete/', views.post_delete, name='post-delete'),
    path('post/<int:pk>/like/', views.like_post, name='like-post'),
    path('user/<str:username>/', views.user_posts, name='user-posts'),
    # API URLs
    path('api/posts/', views.PostListCreateAPIView.as_view(), name='api-posts'),
    path('api/posts/<int:pk>/', views.PostRetrieveUpdateDestroyAPIView.as_view(), name='api-post-detail'),
    path('api/comments/', views.CommentListCreateAPIView.as_view(), name='api-comments'),
    path('api/users/', views.UserListAPIView.as_view(), name='api-users'),
]
