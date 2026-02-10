from django.urls import path,include
from . import views 
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register('vehicles',views.VehicleViewSet, basename='vehicle')

urlpatterns = [
    path('students/', views.studentsView),
    path('students/<int:pk>/', views.studentDetailView),
    path('employees/',views.Employees.as_view()),
    path('employees/<int:pk>/', views.EmployeeDetail.as_view()),
    # path('vehicles/',views.VehicleListCreate.as_view()),
    # path('vehicles/<int:pk>/', views.VehicleDetail.as_view())
    path('',include(router.urls)),
    path('blogs/',views.BlogsView.as_view()),
    path('comments/',views.CommentsView.as_view()),
    path('blogs/<int:pk>/', views.BlogDetail.as_view()),
    path('comments/<int:pk>/', views.CommentDetail.as_view()),
]