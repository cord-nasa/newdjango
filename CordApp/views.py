from urllib import response
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from CordApp.models import *
from CordApp.serializer import *

from rest_framework import status
from rest_framework.views import APIView
# Create your views here.

class LoginPage(View):
    def get(self, request):
        return render(request, "login.html")
    def post (self, request):
        username =request.POST['username']
        password = request.POST['password']
        try:
            login_obj=LoginTable.objects.get(Username=username,Password=password)
            if login_obj.UserType=='admin':
                return HttpResponse('''<script>alert("Welcome to Admin Panel");window.location="/adminhome";</script>''')
        except LoginTable.DoesNotExist:
                return HttpResponse('''<script>alert("Invalid Credentials");window.location="/";</script>''')

    
class viewuserpage(View):
    def get(self, request):
        user_obj = UserTable.objects.all()
        return render(request, "user.html", {'val': user_obj})

class ApproveUser(View):
    def get(self, request, lid):
        login_obj = LoginTable.objects.get(id=lid)
        login_obj.UserType = "user"
        login_obj.save()
        return redirect('viewuserpage')

class RejectUser(View):
    def get(self, request, lid):
        login_obj = LoginTable.objects.get(id=lid)
        login_obj.UserType = "reject"
        login_obj.save()
        return redirect('viewuserpage')

class viewbookingpage(View):
    def get(self, request):
        booking_obj = BookingTable.objects.all() 
        return render(request, "viewbooking.html", {'val': booking_obj})
    
class viewcomplaintpage(View):
    def get(self, request):
        complaints_obj = ComplaintsTable.objects.all()
        return render(request, "viewcomplaint.html",{'val': complaints_obj})
    
class SendReply(View):
    def post(self, request, cid):
        complaints_obj = ComplaintsTable.objects.get(id=cid)
        complaints_obj.Reply = request.POST['reply']
        complaints_obj.save()
        return redirect('viewcomplaintpage')
    
class viewfeedbackpage(View):
    def get(self, request):
        feedback_obj = FeedbackTable.objects.all()
        return render(request, "viewfeedback.html",{'val': feedback_obj})

class viewtrippage(View):
    def get( self, request):
        payment_obj = PaymentTable.objects.all()
        return render(request, "viewtrip.html",{'val': payment_obj}) 
    
class adminhome(View):
    def get( self, request):
        admin_obj = TravelRouteTable.objects.all()
        return render(request, "admin_home.html",{'val': admin_obj})
    

##########################API#############################

class LoginAPI(APIView):
    def post(self, request):
        print("###############")
        response_dict = {}


        username = request.data.get("username")
        password = request.data.get("Password")
        print("$$$$$$$$$$$$$$", username)
        print("$$$$$$$$$$$$$$", password)
        if not username or not password:
            response_dict["message"] = "Failed"
            return Response(response_dict,  status=status.HTTP_400_BAD_REQUEST)
        t_user = LoginTable.objects.filter(Username=username, Password=password).first()
        print("$$$$$$$$$$$", t_user)
        
        if not t_user:
            response_dict["message"] = "Failed"
            return Response(response_dict, status=status.HTTP_404_NOT_FOUND)
        
        else:
            response_dict["message"] = "Success"
            response_dict["login_id"] = t_user.id
            response_dict["userrole"] = t_user.UserType
            print("response_dict", response_dict)
            return Response(response_dict, status=status.HTTP_200_OK)
        
from rest_framework.response import Response
        


# /////////////////////////////////////// USER API //////////////////////////////////////


class UserReg(APIView):
    def post(self,request):
        print("######### User Registration API #########ngr", request.data)
        user_serial = UserSerializer(data=request.data)
        login_serial = LoginSerializer(data=request.data)

        data_valid = user_serial.is_valid()
        login_valid = login_serial.is_valid()

        if data_valid and login_valid:
            login_profile = login_serial.save()
            user_profile = user_serial.save(LOGIN=login_profile)

            return Response({'msg': 'Registration Successful'}, status=status.HTTP_201_CREATED)
        return Response(user_serial.errors, status=status.HTTP_400_BAD_REQUEST)

# API to view travel routes
class ViewRideTravelRouteAPI(APIView):
    def get(self, request):
        e=TravelRouteTable.objects.filter(RideType='Ride')
        serializer=TravelRouteSerializer(e,many=True)
        print("#########", serializer.data)
        return Response(serializer.data, status=status.HTTP_200_OK)
 #API to book ride or parcel   
class ViewParcelTravelRouteAPI(APIView):
    def get(self, request):
        b=TravelRouteTable.objects.filter(RideType='Parcel')
        serializer=TravelRouteSerializer(b,many=True)
        print("#########", serializer.data)
        return Response(serializer.data, status=status.HTTP_200_OK)

class BookingAPI(APIView):
    def post(self,request):
        print("######### Parcel Booking API #########ngr", request.data)
        serializer=AddBookingSerializer(data=request.data)
        user = UserTable.objects.get(LOGIN__id=request.data.get('USERID'))
        if serializer.is_valid():
            serializer.save(USERID=user, BookingStatus='Pending')
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)    


# API to view parcel bookings
class ViewBookingHistoryAPI(APIView):    
    def get(self, request, lid):
        print("######### View Booking History API #########ngr", lid)
        g=BookingTable.objects.filter(USERID__LOGIN_id=lid)
        serializer=BookingSerializer1(g,many=True)
        print("#########", serializer.data)
        return Response(serializer.data, status=status.HTTP_200_OK)    
    


# /////////////////////////////////////// Traveler API //////////////////////////////////////






















# API to view nearest travelers
class NearestTravelersAPI(APIView):
    def get(self, request):
        a=UserTable.objects.all()
        serializer=UserSerializer(a,many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
# API to view complaints and reply
    
class ComplaintReplyAPI(APIView):
    def get(self, request, lid):
        C=ComplaintsTable.objects.filter(USERID__LOGIN_id=lid)
        serializer=ComplaintsSerializer(C,many=True)
        print("#########", serializer.data)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self,request,lid):
        user_obj = UserTable.objects.get(id=lid)
        complaint_obj = ComplaintsTable()
        complaint_obj.Subject = request.data.get('Subject')
        complaint_obj.USERID = user_obj
        complaint_obj.BOOKINGID = request.data.get('BOOKINGID')
        complaint_obj.Description = request.data.get('Description')
        complaint_obj.Reply = request.data.get('Reply')
        complaint_obj.save()
        serializer=ComplaintsSerializer(complaint_obj)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
 # API to view feedback and reply   
class FeedbackReplyAPI(APIView):
    def get(self, request):
        d=FeedbackTable.objects.all()
        serializer=FeedbackSerializer(d,many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# API to view earnings
class ViewEarningsAPI(APIView):
    def get(self, request):
        h=PaymentTable.objects.all()
        serializer=PaymentSerializer(h,many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# API to view feedbacks
class ViewFeedbackAPI(APIView):
    def get(self, request):
        i=FeedbackTable.objects.all()
        serializer=FeedbackSerializer(i,many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class SendComplaintsAPI(APIView):
    def post(self,request,id):
        guardian=BookingTable.objects.get(USERID=id)
        serializer=BookingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(guardian=guardian)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SendFeedbackAPI(APIView):
    def post(self,request,id):
        guardian=FeedbackTable.objects.get(USERID__LOGIN_id=id)
        serializer=FeedbackSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(guardian=guardian)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AddTravelRouteAPI(APIView):
    def post(self,request,id):
        print("######### Add Travel Route API #########ngr", request.data)
        print("######### A---------------r", id)
        TRAVELER=UserTable.objects.get(LOGIN_id=id)
        serializer=AddTravelRouteSerializer(data=request.data)
        if serializer.is_valid():
            print("######### B---------------r")
            serializer.save(TRAVELERID=TRAVELER)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VerifyRideBookingAPI(APIView):
    def get(self, request, id): 
        print("######### Verify Ride Booking API #########ngr", id) 
        # Changed from GET to POST for saving data
        try:
            
            booking = BookingTable.objects.filter(TRAVELERID__TRAVELERID__LOGIN_id=id)
            print("Booking fetched: ", booking) 
            if not booking:
                return Response({"error": "No booking found for this ID"}, status=status.HTTP_404_NOT_FOUND)
            serializer = BookingSerializer(booking, many=True)
            print("Serialized data:------------- ", serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
            

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class VerifyParcelBookingAPI(APIView):
    def post(self,request,id):
        guardian=BookingTable.objects.get(USERID=id)
        serializer=BookingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(guardian=guardian)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

