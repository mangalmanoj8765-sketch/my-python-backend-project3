from random import randint
from django.http import JsonResponse
from django.shortcuts import render

import url2
from url2.models import Url, User
from django.db.models import Q
from django.core.mail import send_mail

# Create your views here.
#create--> signup 
def create(request):
    data=User.objects.filter(Q(email=request.POST.get('email')) | Q(user_name=request.POST.get('username')))
    print(data)
    if len(data)>0:                    
        return JsonResponse("this username or email already exist",safe=False)
    ot=otp(4)
    send_mail('otp verification',
               'your otp is'+ot,
               'mangalmanoj34@gmail.com',
               [request.POST.get('email')])
    user=User(user_name=request.POST.get('username'),email=request.POST.get('email'),password=request.POST.get('password'),otp=ot, is_verified=0)
    user.save()
    return JsonResponse("profile created successfully",safe=False)

def otp(digit):                 # It is only function not API
    otp=[]
    for i in range(digit):
        num=randint(0,9)
        otp.append(str(num))     #string join yani concate hoti hai , number nahi.
    return ''.join(otp)
       
def verify(request):
    mail=request.POST.get('email')
    ot=request.POST.get('otp')
    try:
        data=User.objects.get(email=mail)
        if data.otp==ot:
            data.is_verified=1
            data.save()
            return JsonResponse("your account has been successfully verified",safe=False)
        return JsonResponse("your otp is incorrect",safe=False)
    except url2.models.User.DoesNotExist: 
        return JsonResponse("your email is incorrect",safe=False)
    

def login(request):
    try:
        data=User.objects.get(email=request.POST.get('email'),password=request.POST.get('password'))
        if data.is_verified==1:
            return JsonResponse("login successfully",safe=False)
        else:
            return JsonResponse("your account is not verified",safe=False)
    except url2.models.User.DoesNotExist: 
        return JsonResponse("either email or password is incorrect",safe=False)
    
#isme apnne banaya hai password i mean otp call kiya hai.
def forgot_password(request):
    try:
        data=User.objects.get(user_name=request.GET.get('username'))
        pwd=otp(8)
        send_mail('new password',
                  'your new password is '+pwd,
                  'mangalmanoj34@gmail.com',
                  [data.email])
        data.password=pwd
        data.save()
    except url2.models.User.DoesNotExist: 
        return JsonResponse("username is not valid",safe=False)
    return JsonResponse("your new password has been sent over the mail",safe=False)

# isme 'user' khud se apna new password bana raha hai.
def change_password(request):
    try:
        data=User.objects.get(user_name=request.POST.get('username'),password=request.POST.get('oldpassword'))
        data.password=request.POST.get('newpassword')
        data.save()
    except url2.models.User.DoesNotExist: 
        return JsonResponse("either username or oldpassword is incorrect",safe=False)
    return JsonResponse("password has been changed successfully",safe=False)

#yeah hai filter()method se.

def url_shortner(request):
    short=request.POST.get('shorturl')
    uid=request.POST.get('userid')
    long=request.POST.get('longurl')
    data=Url.objects.filter(short_url='mm.cc/'+short)
    if len(data)>0:
        return JsonResponse("That custom hash is already in use",safe=False)
    if uid==None:
        uid=0
    url=Url(long_url=long,short_url='mm.cc/'+short,user_id=uid)
    url.save()
    return JsonResponse("short url successfully created",safe=False)

#yeah hai get()method se.
#def url_shortner(request):
#    long=request.POST.get('longurl')
#    short=request.POST.get('shorturl')
#    uid=request.POST.get('userid')  
#    try:
#        data=Url.objects.get(short_url='mm.cc/'+short)
#        if data.long_url==long:
#            return JsonResponse("That custom hash is already in use",safe=False)
#        if uid==None:
#            uid=0
#        url=Url(long_url=long,short_url='mm.cc/'+short,user_id=uid)
#        url.save()
#        return JsonResponse("short url successfully created",safe=False)
#    except url2.models.Url.DoesNotExist:
#        return JsonResponse("short url is incorrect",safe=False)

# isme short url ke corressponding jo long url wo dega.    
def get_long_url(request):
    try:
        data=Url.objects.get(short_url='mm.cc/'+request.GET.get('shorturl'))
        result={data.short_url:data.long_url}
        return JsonResponse(result)
    except url2.models.Url.DoesNotExist:
        return JsonResponse("this short url is not linked with any url",safe=False)
    
def get_all_url(request):
    data=Url.objects.filter(user_id=request.GET.get('userid'))
    result={}
    for obj in data:
        result[obj.short_url]=obj.long_url
    return JsonResponse(result)


def mail(request):
    send_mail('urgent information',
              'this mail is very important',
              'mangalmanoj34@gmail.com',
              ['manojmangal.mech24@jecrc.ac.in'])
    return JsonResponse("This mail is transfer successfully",safe=False)
