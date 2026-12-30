from django.urls import path

from .views.post_view import PostView
from .views.post_views_exercice import PostDetailViewExc

urlpatterns = [
    path('', PostView.as_view(), name='home'),
    path('post-exercice/', PostDetailViewExc.as_view(), name='post_exercice')
]