from rest_framework import serializers
from booking.models import Booking
from events.models import Event


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model=Booking
        fields='_all_'
        read_only_fields=['id','user','created_at','ticket_code']

    def validate(self, data):
        #data-- client side data

        #event,seats,amount,status
        event=data['event']
        seats=data['seats']
        if event.available_seats<seats:
            raise serializers.ValidationError("slots full ")
        return data

