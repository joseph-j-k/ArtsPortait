from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from django.core.mail import send_mail
import random
from django.conf import settings


# Create your views here.
def index(request):
       return render(request,"Guest/index.html")

def about(request):
       return render(request,"Guest/about.html")

def gallery(request):
       return render(request,"Guest/gallery.html")

def Login(request):
        if request.method == "POST":
                 email = request.POST.get("txtemail")
                 password = request.POST.get("pass")
                 usercount = tbl_user.objects.filter(user_email=email,user_password=password).count()
                 artistcount = tbl_artist.objects.filter(artist_email=email,artist_password=password).count()
                 deliveryboycount = tbl_deliveryboy.objects.filter(deliveryboy_email=email,deliveryboy_password=password).count()
                 admincount = tbl_Adminreg.objects.filter(Adminreg_Email=email,Adminreg_password=password).count()


                 if usercount > 0:
                        user = tbl_user.objects.get(user_email=email,user_password=password)
                        if user.user_status == 0:
                            return render(request, "Guest/Login.html",{"msg":"Your Registration is pending Thank you.."})
                        elif user.user_status == 2:
                            return render(request, "Guest/Login.html",{"msg":"Your Registration is rejected Thank you.."})
                        else:
                            request.session["uid"] = user.id
                            return redirect("User:homepage")
                 
                 elif artistcount > 0:
                        artist = tbl_artist.objects.get(artist_email=email,artist_password=password)
                        if artist.artist_status == 0:
                            return render(request, "Guest/Login.html",{"msg":"Your Registration is pending Thank you.."})
                        elif artist.artist_status == 2:
                            return render(request, "Guest/Login.html",{"msg":"Your Registration is rejected Thank you.."})
                        else:
                            request.session["aid"] = artist.id
                            return redirect("Artist:artisthomepage")
                        
                 elif deliveryboycount > 0:
                        deliveryboy = tbl_deliveryboy.objects.get(deliveryboy_email=email,deliveryboy_password=password)
                        if deliveryboy.deliveryboy_status == 0:
                            return render(request, "Guest/Login.html",{"msg":"Your Registration is pending Thank you.."})
                        elif deliveryboy.deliveryboy_status == 2:
                            return render(request, "Guest/Login.html",{"msg":"Your Registration is rejected Thank you.."})
                        else:
                            request.session["did"] = deliveryboy.id
                            return redirect("DeliveryBoy:dhomepage")
                 
                 elif admincount > 0:
                        admin = tbl_Adminreg.objects.get(Adminreg_Email=email,Adminreg_password=password)
                        request.session["adid"] = admin.id
                        return redirect("Admin:adminhomepage")
                 else:
                        return render(request, 'Guest/Login.html',{"msg":"Invalid Email or Password"})
        else:
               return render(request, 'Guest/Login.html')

def UserRegistration(request):
        dis = tbl_district.objects.all()
        if request.method == "POST":
               tbl_user.objects.create(user_name=request.POST.get("txtname"),
                                  user_email=request.POST.get("txtemail"),
                                  user_contact=request.POST.get("txtcontact"),
                                  user_address=request.POST.get("txtaddress"),
                                  user_password=request.POST.get("pass"),
                                  user_photo=request.FILES.get("txtphoto"),
                                   place=tbl_place.objects.get(id=request.POST.get("place")))
               return redirect("Guest:UserRegistration")
        else:
               return render(request, 'Guest/UserRegistration.html',{"district":dis})

def ajaxplace(request):
    place = tbl_place.objects.filter(district = request.GET.get("did"))
    return render (request, 'Guest\AjaxPlace.html',{"place":place})



def artist(request):
        dis = tbl_district.objects.all()
        if request.method == "POST":
               tbl_artist.objects.create(artist_name=request.POST.get("txtname"),
                                  artist_email=request.POST.get("txtemail"),
                                  artist_contact=request.POST.get("txtcontact"),
                                  artist_address=request.POST.get("txtaddress"),
                                   artist_photo=request.FILES.get("txtphoto"),
                                  artist_proof=request.FILES.get("txtproof"),
                                    artist_password=request.POST.get("pass"),
                                   place=tbl_place.objects.get(id=request.POST.get("place")))
               return redirect("Guest:artist")
        else:
               return render(request, 'Guest/Artist.html',{"district":dis})
        
def deliveryboy(request):
        dis = tbl_district.objects.all()
        if request.method == "POST":
               tbl_deliveryboy.objects.create(deliveryboy_name=request.POST.get("txtname"),
                                  deliveryboy_email=request.POST.get("txtemail"),
                                  deliveryboy_contact=request.POST.get("txtcontact"),
                                  deliveryboy_address=request.POST.get("txtaddress"),
                                  deliveryboy_photo=request.FILES.get("txtphoto"),
                                  deliveryboy_proof=request.FILES.get("txtproof"),
                                  deliveryboy_password=request.POST.get("pass"),
                                   place=tbl_place.objects.get(id=request.POST.get("place")))
               return redirect("Guest:deliveryboy")
        else:
               return render(request, 'Guest/DeliveryBoy.html',{"district":dis})




def forgotpassword(request):
    if request.method == "POST":
        email = request.POST.get("txt_email")

        otp = random.randint(111111, 999999)

        # Check user
        if tbl_user.objects.filter(user_email=email).exists():
            user = tbl_user.objects.get(user_email=email)
            request.session["fid"] = user.id
            request.session["type"] = "user"

        # Check artist
        elif tbl_artist.objects.filter(artist_email=email).exists():
            artist = tbl_artist.objects.get(artist_email=email)
            request.session["fid"] = artist.id
            request.session["type"] = "artist"

        # Check delivery boy
        elif tbl_deliveryboy.objects.filter(deliveryboy_email=email).exists():
            deliveryboy = tbl_deliveryboy.objects.get(deliveryboy_email=email)
            request.session["fid"] = deliveryboy.id
            request.session["type"] = "deliveryboy"

        else:
            return render(request, "Guest/ForgotPassword.html",
                          {"msg": "Email not found"})

        # Store OTP
        request.session["otp"] = otp

        # Send Mail
        send_mail(
            subject='Forgot Password OTP',
            message=f"Your OTP is {otp}",
            from_email=settings.EMAIL_HOST_USER,  # better than hardcoded
            recipient_list=[email],
            fail_silently=False,
        )

        return render(request, "Guest/OTP.html", {"msg": "OTP Sent"})

    return render(request, "Guest/ForgotPassword.html")



def otp(request):
    if request.method == "POST":
        inp = request.POST.get("txt_otp")

        if not inp or not inp.isdigit():
            return render(request, "Guest/OTP.html", {"msg": "Invalid OTP"})

        inp_otp = int(inp)

        if inp_otp == request.session.get("otp"):
            return redirect("Guest:newpass")
        else:
            return render(request, "Guest/OTP.html", {"msg": "OTP Does not match..!!"})

    return render(request, "Guest/OTP.html")
    

def newpass(request):
    if request.method == "POST":
        new = request.POST.get("txt_new_pass")
        con = request.POST.get("txt_con_pass")

        if new == con:
            fid = request.session.get("fid")
            typ = request.session.get("type")

            if typ == "user":
                obj = tbl_user.objects.get(id=fid)
                obj.user_password = con
                obj.save()

            elif typ == "artist":
                obj = tbl_artist.objects.get(id=fid)
                obj.artist_password = con
                obj.save()

            elif typ == "deliveryboy":
                obj = tbl_deliveryboy.objects.get(id=fid)
                obj.deliveryboy_password = con
                obj.save()

            return render(request, "Guest/NewPassword.html",
                          {"msg1": "Password Updated Successfully"})
        else:
            return render(request, "Guest/NewPassword.html",
                          {"msg": "Password mismatch"})

    return render(request, "Guest/NewPassword.html")