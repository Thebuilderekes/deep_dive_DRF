from django.urls import path
#from .views import singleObjAPIView, multipleObjAPIView
# from . import views
#from .views import singleObjGenericView, multipleObjGenericView
#from .views import multipleObjConcreteView, singleObjConcreteView

from rest_framework.routers import DefaultRouter
from .views import PersonViewSet

router = DefaultRouter()
router.register(r"persons", PersonViewSet, basename="person")

urlpatterns = router.urls



#urlpatterns = [
#paths using  function based view
#        path('singleobj/<int:pk>/', views.singleObj),
#        path('multipleobj/', views.multipleObj)

# paths using APIView
#        path('singleobj/<int:pk>/', singleObjAPIView.as_view(),  name='single_obj_item'),
#        path('multipleobj/', multipleObjAPIView.as_view(), name='multiple_obj_list')


# paths using GenericAPIView
#        path('singleobj/<int:pk>/', singleObjGenericView.as_view(),  name='single_obj_item'),
#        path('multipleobj/', multipleObjGenericView.as_view(), name='multiple_obj_list')
#

#path("multipleobj/", multipleObjConcreteView.as_view(), name="person-list"),
 #   path("singleobj/<int:pk>/", singleObjConcreteView.as_view(), name="person-detail")

#        ]
