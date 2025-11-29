# payments/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'payments', views.PaymentViewSet, basename='payment')
router.register(r'reviews', views.ReviewViewSet, basename='review')
router.register(r'reports', views.ReportViewSet, basename='report')
router.register(r'blocks', views.UserBlockViewSet, basename='user-block')

urlpatterns = [
    path('', include(router.urls)),
    path('initiate-payment/<int:booking_id>/', views.InitiatePaymentView.as_view(), name='initiate-payment'),
    path('confirm-payment/', views.ConfirmPaymentView.as_view(), name='confirm-payment'),
    path('my-reviews/', views.MyReviewsView.as_view(), name='my-reviews'),
    path('teacher-reviews/<int:teacher_id>/', views.TeacherReviewsView.as_view(), name='teacher-reviews'),
    path('notifications/', views.NotificationListView.as_view(), name='notifications'),
    path('notifications/mark-read/', views.MarkNotificationsReadView.as_view(), name='mark-notifications-read'),
]