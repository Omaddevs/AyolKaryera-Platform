from django.urls import path
from rest_framework.routers import SimpleRouter

from .views import WorkersListApi, EmployersListApi, WorkersViewSet, WorkersDetailApiView, WorkersUpdateApiView, WorkersDeleteApiView, WorkersCreateApiView, EmployersCreateApiView, EmployersUpdateApiView, EmployersDeleteApiView, EmployersDetailApiView

router = SimpleRouter()
router.register('workers', WorkersViewSet, basename='workers')
urlpatterns = [

    #workers

    # path('workers-list', WorkersListApi.as_view()),
    # path('<int:pk>/worker-update', WorkersUpdateApiView.as_view()),
    # path('<int:pk>/worker-delete', WorkersDeleteApiView.as_view()),
    # path('workers-create', WorkersCreateApiView.as_view()),
    # path('worker/<int:pk>', WorkersDetailApiView.as_view()),
    #
    #
    # #employers
    # path('employers-list', EmployersListApi.as_view()),
    # path('employers-detail/<int:pk>', EmployersDetailApiView.as_view()),
    # path('employers-update/<int:pk>', EmployersUpdateApiView.as_view()),
    # path('employers-delete/<int:pk>', EmployersDeleteApiView.as_view()),
    # path('employers-create', EmployersCreateApiView.as_view()),

]

urlpatterns = urlpatterns + router.urls
