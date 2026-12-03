from datetime import timedelta
from urllib import request

from django.db.migrations import serializer
from django.shortcuts import render, get_object_or_404
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from booking.models import Booking
from booking.permissions import IsCustomerOrReadOnly
from booking.serializers import BookingSerializer
from rest_framework import status
from rest_framework.response import Response

# Create your views here.


class BookingListCreate(APIView):
    permission_classes = [IsCustomerOrReadOnly]
    authentication_classes = [TokenAuthentication]

    def post(self, request):
        serializer_instance = BookingSerializer(data=request.data)

        if serializer_instance.is_valid():
            serializer_instance.save(user=request.user)

            return Response(
                serializer_instance.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer_instance.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def get(self,request):  # list of all bookings
        if request.user.role=="customer":
            #each customer can view their booking list
            b=Booking.objects.filter(user=request.user)

        else:#organizer of the event(event__organizer) can view their event booking
            b=Booking.objects.filter(events_organizer=request.user)  #event_organizer means to check the event organizer if a booking is done to specific event their organizer can only view

        serializer_instance=BookingSerializer(b,many=True)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)



# owner of the booking can retrieve update and deleted
class BookingDelete(APIView): # read a specific booking
    permission_classes = [IsCustomerOrReadOnly]
    authentication_classes = [TokenAuthentication]
    # def get(self, request, pk):
    #
    #     b= get_object_or_404(Booking, id=pk)
    #     self.check_object_permissions(request, b)
    #
    #     serializer_instance = BookingSerializer(b)
    #     return Response(serializer_instance.data, status=status.HTTP_201_CREATED)
    #
    # def put(self,request,pk): #update a specific booking
    #     b= get_object_or_404(Booking, id=pk)
    #     self.check_object_permissions(request,b)
    #     serializer_instance=BookingSerializer(instance=b,data=request.data)
    #     if serializer_instance.is_valid():
    #         serializer_instance.save()
    #         return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
    #     else:
    #         return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,pk): #delete a specific booking
        booking= get_object_or_404(Booking, id=pk)
        self.check_object_permissions(request, booking)
        if(booking.status in ['pending','cancelled','expired'])
            booking.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        else:
            return Response("CANNOT DELETE BOOKING",status=status.HTTP_400_BAD_REQUEST)


class BookingCancel(APIView):
    permission_classes = [IsCustomerOrReadOnly]
    authentication_classes = [TokenAuthentication]
    def put(self,request,pk):
        booking=get_object_or_404(Booking,pk)
        if booking.status=="pending":
            booking.status="cancelled"
            booking.save()
            return Response({"message":"PENDING BOOKING CANCELLED"},status=status.HTTP_200_OK)
        elif booking.status=="confirmed":
            booking.status="refund_initiated"
            booking.save()
            return Response({"message":"CONFIRMED BOOKING CANCELLED"},status=status.HTTP_200_OK)
        else:
            return Response({"message":"CANNOT CANCEL BOOKING"})
from datetime import datetime
class Payment(APIView):
    permission_classes = [IsCustomerOrReadOnly]
    authentication_classes = [TokenAuthentication]
    def put(self,request,pk):
        booking=get_object_or_404(Booking,id=pk)
        if (booking.status=="pending"):
            #check whether booking expired or not
            expiry_time=booking.created_at+timedelta(minutes=15)
            if datetime.now()>expiry_time:
                booking.status=="expired"
                booking.save()
                return Response({"message":"Your Booking expired.please book again"},status=status.HTTP_400_BAD_REQUEST)            # if expired check status to expired and return respons

            # else continue to payment through razorpay



