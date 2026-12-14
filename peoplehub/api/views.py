from django.shortcuts import get_object_or_404
#from rest_framework.decorators import api_view
#from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics, mixins
from rest_framework import viewsets
from rest_framework import status
from .models import Person
from .serializers import PersonModelSerializer


## This is a function based api view
# @api_view(["GET", "POST", "PATCH", "DELETE"])
# def singleObj(request, pk=None):
#     if request.method == "POST":
#         serializer = PersonModelSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     person = get_object_or_404(Person, pk=pk)
#
#     if request.method == "GET":
#         serializer = PersonModelSerializer(person)
#         return Response(serializer.data)
#
#     if request.method == "PATCH":
#         serializer = PersonModelSerializer(person, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(
#         {"message": "Person updated successfully"},
#         status=status.HTTP_200_OK,
#     )
#
#     # DELETE
#     person.delete()
#     return Response(status=status.HTTP_204_NO_CONTENT)
#
# @api_view(["GET"])
# def multipleObj(request):
#     people = Person.objects.all()  #type: ignore
#     serializer = PersonModelSerializer(people, many=True)
#     return Response(serializer.data)


#This is class based views with APIView from rest_framework.views though better than the first function based views, but it can make us repeat the verbs for teach verb logic across the views. This is where GenericAPIView comes in which will allow us to make things shorter code using mixins


# class singleObjAPIView(APIView):
#
#     def get(self, request, pk):
#         person = get_object_or_404(Person, pk=pk)
#         serializer = PersonModelSerializer(person)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     def put(self, request, pk):
#         person = get_object_or_404(Person, pk=pk)
#         serializer = PersonModelSerializer(person, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(
#             {
#                 "message": "Person replaced successfully",
#                 "data": serializer.data,
#             },
#             status=status.HTTP_200_OK,
#         )
#
#     def patch(self, request, pk):
#         person = get_object_or_404(Person, pk=pk)
#         serializer = PersonModelSerializer(person, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(
#             {
#                 "message": "Person updated successfully",
#                 "data": serializer.data,
#             },
#             status=status.HTTP_200_OK,
#         )
#
#     def delete(self, request, pk):
#         person = get_object_or_404(Person, pk=pk)
#         person.delete()
#         return Response(
#             {"message": "Person deleted successfully"},
#             status=status.HTTP_204_NO_CONTENT,
#         )



# class multipleObjAPIView(APIView):
#     def get(self, request):
#         people = Person.objects.all()  #type: ignore
#         serializer = PersonModelSerializer(people, many=True)
#         return Response(serializer.data)
#
#     def post(self, request):
#             serializer = PersonModelSerializer(data=request.data)
#             serializer.is_valid(raise_exception=True)
#             serializer.save()
#             return Response(
#                 {
#                     "message": "Person created successfully",
#                     "data": serializer.data,
#                 },
#                 status=status.HTTP_201_CREATED,
#             )


# This can be further simplified using concrete view classes
# class multipleObjGenericView(
#     mixins.ListModelMixin,
#     mixins.CreateModelMixin,
#     generics.GenericAPIView,
# ):
#     queryset = Person.objects.all()  # type: ignore
#     serializer_class = PersonModelSerializer
#
#     def get(self, request, *args, **kwargs):
#         return self.list(request, *args, **kwargs)
#
#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)
#
#
# class singleObjGenericView(
#     mixins.RetrieveModelMixin,
#     mixins.UpdateModelMixin,
#     mixins.DestroyModelMixin,
#     generics.GenericAPIView,
# ):
#     queryset = Person.objects.all()  # type: ignore
#     serializer_class = PersonModelSerializer
#
#     def get(self, request, *args, **kwargs):
#         return self.retrieve(request, *args, **kwargs)
#
#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)
#
#     def patch(self, request, *args, **kwargs):
#         return self.partial_update(request, *args, **kwargs)
#
#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)
#
#


# this works but can also be simplified using viewsets and router that automatically creates all the paths

# class multipleObjConcreteView(generics.ListCreateAPIView):
#     queryset = Person.objects.all()  # type: ignore
#     serializer_class = PersonModelSerializer
#
#
# class singleObjConcreteView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Person.objects.all()  # type: ignore
#     serializer_class = PersonModelSerializer


class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.all()  # type: ignore
    serializer_class = PersonModelSerializer
