from rest_framework import serializers
from CordApp.models import*

class LoginSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoginTable
        fields = ['Username', 'Password', 'UserType']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserTable
        fields = ['Name', 'PhoneNo', 'Email', 'Place']

class AddBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookingTable
        fields = ['PickupLocation', 'DropLocation', 'TRAVELERID']


class BookingSerializer(serializers.ModelSerializer):
    Name = serializers.CharField(source='USERID.Name')
    PhoneNo = serializers.CharField(source='USERID.PhoneNo')
    StartingTime = serializers.TimeField(source='TRAVELERID.StartingTime')
    EndingTime = serializers.TimeField(source='TRAVELERID.EndingTime')
    Amount = serializers.FloatField(source='TRAVELERID.Amount')
    spaceavailability = serializers.CharField(source='TRAVELERID.SpaceAvailability')

    class Meta:
        model = BookingTable
        fields = ['PickupLocation', 'DropLocation', 'TRAVELERID','PhoneNo', 'Name', 'StartingTime', 'EndingTime', 'Amount', 'spaceavailability']

class BookingSerializer1(serializers.ModelSerializer):
    RideAvailability = serializers.CharField(source='TRAVELERID.RideAvailability')
    SpaceAvailability = serializers.CharField(source='TRAVELERID.SpaceAvailability')
    Amount = serializers.FloatField(source='TRAVELERID.Amount')
    RideType = serializers.CharField(source='TRAVELERID.RideType')
    StartingTime = serializers.TimeField(source='TRAVELERID.StartingTime')
    EndingTime = serializers.TimeField(source='TRAVELERID.EndingTime')
    StartLocation = serializers.CharField(source='TRAVELERID.StartLocation')
    EndLocation = serializers.CharField(source='TRAVELERID.EndLocation')
    Name = serializers.CharField(source='TRAVELERID.TRAVELERID.Name')
    PhoneNo = serializers.CharField(source='TRAVELERID.TRAVELERID.PhoneNo')
    Email = serializers.CharField(source='TRAVELERID.TRAVELERID.Email')
    place = serializers.CharField(source='TRAVELERID.TRAVELERID.Place')
    class Meta:
        model = BookingTable
        fields = ['PickupLocation', 'DropLocation','BookingStatus', 'Amount', 'BookingDate', 'OtpCode','RideAvailability','SpaceAvailability','RideType','StartingTime','EndingTime','StartLocation','EndLocation','Name','PhoneNo','Email','place']

class ComplaintsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComplaintsTable
        fields = ['USERID', 'BOOKINGID', 'Subject', 'Description', 'Reply', 'ComplaintDate']

class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeedbackTable
        fields = ['USERID', 'BOOKINGID', 'Rating', 'Comment', 'FeedbackDate']

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentTable
        fields = ['USERID', 'BOOKINGID', 'TransactionType', 'Amount', 'TransactionDate']

class TravelRouteSerializer(serializers.ModelSerializer):

    drivername = serializers.CharField(source='TRAVELERID.Name')
    driverphone = serializers.CharField(source='TRAVELERID.PhoneNo')

    class Meta:
        model = TravelRouteTable
        fields = ['id', 'TRAVELERID', 'StartLocation', 'EndLocation', 'SpaceAvailability', 'RideAvailability', 'StartingTime', 'EndingTime', 'RideType', 'Amount','drivername','driverphone'] 


class AddTravelRouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = TravelRouteTable
        fields = ['StartLocation', 'EndLocation', 'SpaceAvailability', 'RideAvailability', 'StartingTime', 'EndingTime', 'RideType', 'Amount'] 