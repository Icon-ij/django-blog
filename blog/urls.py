from django.urls import path
from .import views
from .views import BlogCreateView, BlogUpdateView,BlogDeleteView


urlpatterns = [
    path('', views.base, name='base'),
    path('blog/', views.bloglist, name='bloglist'),
    path('blog/<int:pk>/details', views.blogdetail, name='blogdetail'),
    path('blog/create/', BlogCreateView.as_view(), name='blogcreate' ),
    path('blog/<int:pk>/update', BlogUpdateView.as_view(), name='blogupdate' ),
    path('blog/<int:pk>/delete', BlogDeleteView.as_view(), name='blogdelete'),
]
