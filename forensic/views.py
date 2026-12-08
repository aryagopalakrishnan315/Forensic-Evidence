from django.shortcuts import render,HttpResponse
from datetime import date,datetime
import  datetime

from flask import jsonify, make_response
from forensic.models import *
# Create your views here.

import json
from web3 import Web3, HTTPProvider
from django.core.mail import send_mail



# truffle development blockchain address
blockchain_address = 'HTTP://127.0.0.1:9545'
# Client instance to interact with the blockchain
web3 = Web3(HTTPProvider(blockchain_address))
# Set the default account (so we don't need to set the "from" for every transaction call)
web3.eth.defaultAccount = web3.eth.accounts[0]
compiled_contract_path = 'E:/forensic/forensic/node_modules/.bin/build/contracts/forensic.json'
# Deployed contract address (see `migrate` command output: `contract address`)
deployed_contract_address = '0xD0BA5793cd6412E6D7eFA6556356Dff05A2385AB'
syspath=r"E:\forensic\forensic\static\\"


# from .chatbot_model import chatbot_response,pairs

# from django.shortcuts import render
# from django.http import JsonResponse
# from .chatbot_model import chatbot_response  # Import the chatbot response function

# # View for rendering the chat interface


# def chatbot_view(request):
#     return render(request, 'chat.html')
# def chatbot_response(user_message):
#     # Check for a matching response
#     for question, answer in pairs:
#         if user_message.lower() == question.lower():
#             return answer
#     # Return a default response if no match is found
#     return "Please feel free to ask something else!"

# def chatbot_message(request):
#     if request.method == 'POST':
#         try:
#             data = json.loads(request.body)
#             user_message = data.get('message', '')

#             if not user_message:
#                 return JsonResponse({'error': 'No message provided'}, status=400)

#             bot_response = chatbot_response(user_message)
#             print(bot_response, "---------------------------------------")

#             return JsonResponse({'response': bot_response})
        
#         except Exception as e:
#             return JsonResponse({'error': str(e)}, status=500)

#     return JsonResponse({'error': 'Invalid request'}, status=400)



def index(request):
    return render(request,'home.html')


def otp_for_forgot_password(request):
    return render (request,'forgot_password2.html')

def otp_entering_page(request):
    return render (request,'otp_for_forgot_password.html')

def forgot_password(request):
        # if request.session['log']=='out':
        #     return HttpResponse(f"<script>alert('please login');window.location='login'</script>")
        if 'submit' in request.POST:
            otp=0
            uname=request.POST['uname']
            email=request.POST['email']
            request.session['uname']=uname
            request.session['email']=email
            otp = random.randint(1000, 9999)
            request.session['otp']=otp
            subject = 'Your OTP for Registration'
            message = f"""
            Thank you for registering!
            
            Please use the following OTP to verify your account:
            - OTP: {otp}
            
            """
            print(otp,"================")
            from_email = settings.EMAIL_HOST_USER
            recipient_list = [email]
            print(email,"-------------------")

            try:
                send_mail(subject, message, from_email, recipient_list)
            except Exception as e:
                print(f"Error sending email: {e}")  # Log the error
                return HttpResponse(f"<script>alert('Error sending email: {e}');window.location='/login';</script>")
        return render(request,'otp_for_forgot_password.html')



def otp_post_forgot(request): 
    uname=request.session['uname']
    email=request.session['email']
    otpS=request.POST['otpS']
    # print (request.session['otp'])
    # print(otpS)
    if int(request.session['otp']) == int(otpS):
        #     # q="update login set password='%s' where username='%s'"%(password,uname)
        #     # update(q)
        # q=Login.objects.get(username=uname)
        # q.password=password
        # q.save()
        # return "<script>alert('Password changed');window.location='/login'</script>"
    # else:
    #     return "<script>alert('OTP desnot match');window.location='/login'</script>"
        return render(request, 'set_new_password.html')
        # return HttpResponse("<script>alert('Invalid OTP. Please try again.');window.location='/otp_for_registration';</script>")
    else:
        # Return an error message and redirect to login page
        return HttpResponse("<script>alert('Invalid OTP. Please try again.');window.location='/otp_entering_page';</script>")
    
def change_password_on_forgot_password(request):
    if request.method == 'POST':
        uname=request.session.get('uname')
        password=request.POST.get('password')
        if not uname or not password:
            return render(request, 'login.html', {"error": "Invalid request or missing data"})
        try:
            q = login.objects.get(usernames=uname)
            q.password = password  # Update the password
            q.save()
            return HttpResponse(f"<script>alert('Password changed successfully');window.location='/login'</script>")
        except login.DoesNotExist:
            return HttpResponse(f"<script>alert('User not found');window.location='/login'</script>")
    else:
        return HttpResponse(f"<script>alert('Invalid request method');window.location='/login'</script>")











def loginss(request):
    print("sdfghj")
    if request.method=='POST':
        uname=request.POST['uname']
        pwds=request.POST['pwd']
        
        try:
            
            lg=login.objects.get(usernames=uname,password=pwds)
            if lg:

                request.session['login_id']=lg.pk
                lid=request.session['login_id']
                print("==================================================================",request.session['login_id'])
                if lg.usertype=='admin':
                    request.session['log']="in"
                    return HttpResponse("<script>alert('login successfully!');window.location='/admin_home';</script>")
                if lg.usertype=='FORENSIC STAFF':
                    request.session['log']="in"
                    print("")
                    
                    
                    q=forensic_staff.objects.get(login_id=request.session['login_id'])
                    print("*********")
                    print('hiiiiiiii',q)
                    if q:
                        fs_id=q.id
                        request.session['fs_id']=fs_id
                
                    return HttpResponse("<script>alert('login successfully.!');window.location='/staff_home';</script>")
               
                if lg.usertype=='POLICE':
                    request.session['log']="in"
                    qq=police_station.objects.get(login_id=request.session['login_id'])
                    if qq:
                        p_id=qq.id
                        sn=qq.station_name
                        request.session['p_id']=p_id
                        request.session['sn']=sn
                        print("myid",request.session['p_id'])
                    
                
                    return HttpResponse("<script>alert('login successfully');window.location='/police_home';</script>")
                if lg.usertype=='COURT':
                    request.session['log']="in"
                    q=court.objects.get(login_id=request.session['login_id'])
                    if q:
                        c_id=q.id
                        request.session['c_id']=c_id
                        print("myid",request.session['c_id'])
                    
                
                    return HttpResponse("<script>alert('login successfully');window.location='/court_home';</script>")

        except:
            return HttpResponse("<script>alert('login Failed...!!!!');window.location='login';</script>")  
    return render(request,'login.html')


def logout(request):
    request.session['log']="out"
    return HttpResponse("<script>alert('Logout'); window.location='login'</script>")





def police_registration(request):
    if request.method == "POST":
        reg_num = request.POST['reg_num']
        zone = request.POST['zone']
        dis = request.POST['district']
        city = request.POST['city']
        pin = request.POST['pincode']
        st_name = request.POST['stname']
        addr = request.POST['adr']
        email = request.POST['email']
        ph1 = request.POST['num1']
        ph2 = request.POST['altnum']
        uuuu = request.POST['un']

        password = request.POST['pass']
        
        lgs = login(usernames=uuuu, password=password, usertype='POLICE')
        lgs.save()
        
        # Saving the police station details
        qry = police_station(
            st_reg_num=reg_num, 
            zone=zone, 
            district=dis, 
            city=city, 
            pincode=pin, 
            login=lgs, 
            station_name=st_name, 
            address=addr, 
            email=email, 
            phone=ph1, 
            alt_phone=ph2
        )
        qry.save()
        
        # Success message
        return HttpResponse("<script>alert('added successfully');window.location='/login';</script>")

    return render(request, 'police_registration.html')






def court_registration(request):
    if request.method == "POST":
        reg_num=request.POST['regnum']
        crt_name=request.POST['cname']
        ty_court=request.POST['ty_court']
        state=request.POST['state']
        dist=request.POST['dis']
        addr=request.POST['addr']
        pin=request.POST['pin']
        of_phone=request.POST['phone1']
        al_phone=request.POST['phone2']
        of_name=request.POST['name']
        username=request.POST['uname']
        password=request.POST['pass']
        
        lgs = login(usernames=username, password=password, usertype='COURT')
        lgs.save()
        
        # Saving the police station details
        qry = court(
            crt_reg_num=reg_num, 
            c_name=crt_name, 
            ty_crt=ty_court, 
            state=state, 
            login=lgs, 
            district=dist, 
            address=addr, 
            pincode=pin, 
            phone1=of_phone, 
            phone2=al_phone,
            officer_name=of_name
        )
        qry.save()
        
        # Success message
        return HttpResponse("<script>alert('added successfully');window.location='/login';</script>")

    return render(request, 'court_registration.html')
from django.core.files.storage import FileSystemStorage

import random
import uuid
from django.core.mail import send_mail
from django.conf import settings

def admin_add_forensic_staff(request):
    
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    
    if request.method == "POST":
        fname=request.POST['fname']
        lname=request.POST['lname']
        gender=request.POST['r1']
        dob=request.POST['DOB']
        state=request.POST['state']
        dis=request.POST['district']
        city=request.POST['city']
        add=request.POST['addr']
        pin=request.POST['pin']
        phone=request.POST['num']
        alt_ph=request.POST['num1']
        email1=request.POST['email']
        doj=request.POST['doj']
        image=request.FILES['pic']
        fs=FileSystemStorage()
        fns=fs.save(image.name,image)
        num=random.randint(000000,1000000)
        print(num)
        num1=str(num)
        dob1=str(dob)
        lgs = login(usernames=num1, password=dob1, usertype='FORENSIC STAFF')
        lgs.save()
        
        # Saving the police station details
        qry = forensic_staff(
            fname=fname, 
            
            lname=lname, 
            gender=gender, 
            dob=dob, 
            state=state, 
            district=dis, 
            city=city, 
            address=add, 
            pincode=pin, 
            phone=phone, 
            alt_phone=alt_ph,
            email=email1,
            doj=doj,
            photo=fns,
            login=lgs
        )

        subject = 'Test Email'
        message = f"""
            This is a test email from Django.
    
            Here are the details:
            - Username: {num1}
            - Password: {dob1}
        """    
        from_email = settings.EMAIL_HOST_USER  # Using the email set in settings
        recipient_list = [email1]  # List of recipients
    
    # Sending the email
        send_mail(subject, message, from_email, recipient_list)
        # Success message
        qry.save()

        return HttpResponse("<script>alert('added successfully');window.location='/admin_add_forensic_staff';</script>")

    return render(request, 'admin_add_forensic_staff.html')
















def admin_home(request):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")

    return render(request,'admin_home.html')


def admin_view_police(request):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    
    qry1=police_station.objects.all()

    
    return render(request,'admin_view_police.html',{'qry1':qry1})

def admin_delete_police(request,login_id):
    s=police_station.objects.filter(login_id=login_id)
    s.delete()
    q=login.objects.get(id=login_id)
    q.delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/admin_view_police';</script>")

def admin_view_court(request):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    qry1=court.objects.all()
    
    return render(request,'admin_view_court.html',{'qry1':qry1})

def admin_delete_court(request,login_id):
    s=court.objects.filter(login_id=login_id)
    s.delete()
    q=login.objects.filter(id=login_id)
    q.delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/admin_view_court';</script>")


def admin_view_staff(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    qry1=forensic_staff.objects.all()
    return render(request,'admin_view_staff.html',{'qry1':qry1})

def admin_delete_staff(request,login_id):
    s=forensic_staff.objects.get(login_id=login_id)
    s.delete()
    q=login.objects.get(id=login_id)
    q.delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/admin_view_staff';</script>")


def admin_view_crime(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    qry1=crime.objects.all()
    
    return render(request,'admin_view_crime.html',{'qry1':qry1})



def admin_assign_staff_for_examination(request,id):
    curdate = date.today()
    
    # Initialize qry1 as an empty list or query set
    qry1 = []

    # Filter the assign_staff based on the crime_num_id
    q = forensic_staff.objects.filter(id__in=attendance.objects.filter(date=curdate).values('fs_id'))
    
    if q:
        fid = q[0].id
        print("--------------",fid)
        
        # Filter attendance based on fs_id and current date
    qry1 = forensic_staff.objects.filter(
        attendance__date=curdate  # Filter by today's date in the attendance table
    ).exclude(
        id__in=assign_staff.objects.filter(
            status__exact='COLLECTION COMPLETED'  # Exclude those with 'COLLECTION COMPLETED' status
        ).values('fs_id')  # Get the `fs_id` values from `assign_staff`
    ).select_related(
        'login'  # Join `login` through `attendance`
    )

    if request.method == "POST":
        fs_id = request.POST['stf']
        # s = request.POST['id']
        
        # Double check attendance after POST
        qry1 = attendance.objects.filter(fs_id=fid, date=curdate)
        
        if qry1:  # If attendance exists for that date
            # Assign the staff for collection
            lgs = assign_staff(status='ASSIGN STAFF FOR EXAMINATION', crime_num_id=id, fs_id=fs_id)
            lgs.save()
            
            # Get the crime object and update its status
            qq = crime.objects.get(id=id)
            print(qq)
            if qq:
                qq.status = 'ASSIGN STAFF FOR EXAMINATION'
                qq.save()
                
                # Success alert and redirect
                return HttpResponse(f"<script>alert('assigned successfully');window.location='/admin_view_crime';</script>")
        else:
            # Error alert if attendance is not marked
            return HttpResponse(f"<script>alert('Staff has not marked the attendance');window.location='/staff_home';</script>")

    # Render the page with the query result for GET request
    # return render(request, 'admin_assign_staff_for_collection.html', {'qry1': qry1, 'id': id})
    return render(request, 'admin_assign_staff_for_examination.html', {'qry1': qry1, 'id': id})


# def admin_assign_staff_for_examination(request,id):
#     curdate = date.today()

    
#     q = assign_staff.objects.filter(crime_num_id=id)
#     if q:
#         fid=q[0].fs_id

#         qry1=attendance.objects.filter(fs_id=fid,date=curdate)
        
    
    
    
#     if request.method == "POST":
        
        
#         stf=request.POST['stf']
        
#         # q=assign_staff.objects.filter(fs_id=stf,crime_num_id=id)
#         # if not q:
#         lgs = assign_staff(status='ASSIGN STAFF FOR EXAMINATION', crime_num_id=id, fs_id=stf)
#         lgs.save()
#         qq=crime.objects.get(id=id)
#         print(qq)
#         if qq:
#             qq.status='ASSIGN STAFF FOR EXAMINATION'
#             qq.save()
            
#         return HttpResponse("<script>alert('assigned successfully');window.location='/admin_view_crime';</script>")

#     return render(request,'admin_assign_staff_for_examination.html',{'qry1':qry1})




def admin_assign_staff_for_collection(request,id):
    curdate = date.today()
    
    # Initialize qry1 as an empty list or query set
    qry1 = []

    # Filter the assign_staff based on the crime_num_id
    q = forensic_staff.objects.filter(id__in=attendance.objects.filter(date=curdate).values('fs_id'))
    
    if q:
        fid = q[0].id
        print("--------------",fid)
        
        # Filter attendance based on fs_id and current date
    qry1 = forensic_staff.objects.filter(
        attendance__date=curdate  # Filter by today's date in the attendance table
    ).exclude(
        id__in=assign_staff.objects.filter(
            status__exact='COLLECTION COMPLETED'  # Exclude those with 'COLLECTION COMPLETED' status
        ).values('fs_id')  # Get the `fs_id` values from `assign_staff`
    ).select_related(
        'login'  # Join `login` through `attendance`
    )

    if request.method == "POST":
        fs_id = request.POST['fs_id']
        s = request.POST['id']
        
        # Double check attendance after POST
        qry1 = attendance.objects.filter(fs_id=fid, date=curdate)
        
        if qry1:  # If attendance exists for that date
            # Assign the staff for collection
            lgs = assign_staff(status='ASSIGN STAFF FOR COLLECTION', crime_num_id=s, fs_id=fs_id)
            lgs.save()
            
            # Get the crime object and update its status
            qq = crime.objects.get(id=s)
            print(qq)
            if qq:
                qq.status = 'ASSIGN STAFF FOR COLLECTION'
                qq.save()
                
                # Success alert and redirect
                return HttpResponse(f"<script>alert('assigned successfully');window.location='/admin_view_crime';</script>")
        else:
            # Error alert if attendance is not marked
            return HttpResponse(f"<script>alert('Staff has not marked the attendance');window.location='/staff_home';</script>")

    # Render the page with the query result for GET request
    # return render(request, 'admin_assign_staff_for_collection.html', {'qry1': qry1, 'id': id})
    return render(request, 'admin_assign_staff_for_collection.html', {'qry1': qry1, 'id': id})


# def admin_assign_staff_for_collection(request , id):
#     curdate = date.today()

    
#     q = assign_staff.objects.filter(crime_num_id=id)
#     if q:
#         fid=q[0].fs_id
        
#         qry1=attendance.objects.filter(fs_id=fid,date=curdate)

#     if request.method == "POST":
#         fs_id=request.POST['fs_id']
#         s=request.POST['id']
#         qry1=attendance.objects.filter(fs_id=fid,date=curdate)
#         if qry1:
#             lgs = assign_staff(status='ASSIGN STAFF FOR COLLECTION', crime_num_id=s , fs_id=fs_id)
#             lgs.save()
#             qq=crime.objects.get(id=s)
#             print(qq)
#             if qq:
#                 qq.status='ASSIGN STAFF FOR COLLECTION'
#                 qq.save() 
                
#                 return HttpResponse(f"<script>alert('assigned successfully');window.location='/admin_assign_staff_for_collection/{s}';</script>")
#         else:
#             return HttpResponse(f"<script>alert('Staff as not mark the attendance ');window.location='/staff_home';</script>")

#     return render(request,'admin_assign_staff_for_collection.html',{'qry1':qry1,'id':id})



def admin_view_evi_req(request):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    q=request_evidence.objects.all()
    
    
    return render(request,'admin_view_court_req.html',{'q':q}) 



def admin_accept_court_req(request,id):
    q=request_evidence.objects.get(id=id)
    q.status='Accepted'
    d=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    id=web3.eth.get_block_number()
    
    message = contract.functions.add_request_evidence(
    int(id), int(q.court_id), int(q.crime_num_id), 'Accepted', d
).transact({'from': web3.eth.accounts[0]})  # Add 'from' field

    q.save()

    return HttpResponse("<script>alert('accepted successfully');window.location='/admin_view_evi_req';</script>")




def admin_reject_court_req(request, id):
    if request.method == 'POST':
        q = request_evidence.objects.get(id=id)

        rejection_reason = request.POST['fname']
        

        q.status = 'Rejected'
        q.rejection_reason = rejection_reason
        q.save()

        # Smart contract interaction code here...
        d=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        id=web3.eth.get_block_number()
        
        message = contract.functions.add_request_evidence(int(id),int(q.court_id),int(q.crime_num_id),'Rejected',d).transact()
    #     print(message)
        return HttpResponse("<script>alert('Rejected successfully');window.location='/admin_view_evi_req';</script>")
    return render(request,'admin_reject_court_req.html')





# def admin_reject_court_req(request,id):
#     q=request_evidence.objects.get(id=id)
#     q.status='Rejected'
#     d=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     with open(compiled_contract_path) as file:
#         contract_json = json.load(file)  # load contract info as JSON
#         contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
#     contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
#     id=web3.eth.get_block_number()
    
#     message = contract.functions.add_request_evidence(int(id),int(q.court_id),int(q.crime_num_id),'Rejected',d).transact()
#     print(message)
#     q.save()

#     return HttpResponse("<script>alert('rejected successfully');window.location='/admin_view_evi_req';</script>")




# =====================================staff start======================================================================
def staff_home(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    
    
    return render(request,'staff_home.html')


from datetime import date
from django.utils import timezone

# Get today's date (current date)
curdate = date.today()


def staff_add_attendance(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    print("-----------------------",request.session['fs_id'])
    q=attendance.objects.filter(fs_id=request.session['fs_id'],date=curdate)
    if q:
        return HttpResponse("<script>alert('Already marked');window.location='/staff_home';</script>")

    else:
        
        lgs = attendance(status='Present', date=curdate,fs_id=request.session['fs_id'])
        lgs.save()
    
        return HttpResponse("<script>alert('Attendance marked');window.location='/staff_home';</script>")



def staff_profile_updation(request):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    q=forensic_staff.objects.get(id=request.session['fs_id'])
    
    if request.method == "POST":
        
        gen=request.POST['r1']
        email=request.POST['email']
        st=request.POST['state']
        dis=request.POST['district']
        city=request.POST['city']
        addr=request.POST['addr']
        pincode=request.POST['pin']
        phone=request.POST['num']
        alt_ph=request.POST['num1']
        doj=request.POST['doj']
        image=request.FILES['pic']        
        fs=FileSystemStorage()
        fns=fs.save(image.name,image)
        if q:
            q.state=st
            q.district=dis
            q.city=city
            q.gender=gen
            q.address=addr
            q.pincode=pincode
            q.phone=phone
            q.alt_phone=alt_ph
            q.email=email
            q.photo=fns
            q.save()
            
    return render(request,'staff_profile_updation.html',{'h':q})

  
  
  
  
  
def staff_view_case(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    qq=crime.objects.all()
    return render(request,'staff_view_case.html',{'qq':qq})


def stff_view_allocated_cases(request):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    # Just use distinct without the field
    qq = assign_staff.objects.filter(fs_id=request.session['fs_id'])
    print('--------------------',qq)
    return render(request, 'stff_view_allocated_cases.html', {'qq': qq})

def stff_evi_btn(request, id):
    if request.method == "POST":
        if 'evi' in request.POST:
            return HttpResponse(f"<script>window.location='/stff_chs_evi/{id}';</script>")
        if 'digievi' in request.POST:
            return HttpResponse(f"<script>window.location='/digitalevi/{id}';</script>")

    return render(request, 'staff_evi_button.html')



def stff_chs_evi(request, id):
    if request.method == "POST":

        if 'fing' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_enter_fin/{id}';</script>")
        if 'foot' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_enter_foot/{id}';</script>")

        if 'hair' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_enter_hair/{id}';</script>")

        if 'teeth' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_enter_teeth/{id}';</script>")

        # if 'bones' in request.POST:
        #     return HttpResponse(f"<script>window.location='/stf_ent_bon/{id}';</script>")

        if 'post_mortem' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_enter_postmortem_changes/{id}';</script>")

    return render(request, 'staff_choose_evi.html')

def staff_enter_fin(request,id):
    if request.method == "POST":
        patt=request.POST['pattern']
        ref=request.POST['ref_point']
        meth=request.POST['meth_coll']
        info=request.POST['adinfo']
        image=request.FILES['img']
        fs=FileSystemStorage()
        fns=fs.save(image.name,image)
        qry = fingerprint(
            crime_num_id=id, 
            fs_id=request.session['fs_id'], 
            pattern=patt, 
            ref_point=ref, 
            met_of_coll=meth, 
            add_info=info, 
            image=fns, 
            date_time=curdate, 
            f_status='pending'
            )
        qry.save()
        return HttpResponse(f"<script>alert('added successfully');window.location='/stff_chs_evi/{id}';</script>")

    return render(request,'staff_enter_fing.html')


def staff_enter_foot(request,id):
    if request.method == "POST":
        len_right_ft=request.POST['len_rgt_foot']
        len_left_ft=request.POST['len_lft_foot']
        wdt_right_ft=request.POST['wdt_rgt_foot']
        wdt_left_ft=request.POST['wdt_lft_foot']
        add_inf=request.POST['add_info']
        heigh=request.POST['height']
        gen=request.POST['gender']
        qry = footprint(
            crime_num_id=id, 
            fs_id=request.session['fs_id'], 
            left_len=len_right_ft, 
            left_width=len_left_ft, 
            right_len=wdt_right_ft, 
            right_width=wdt_left_ft, 
            add_info=add_inf, 
            height=heigh, 
            gender=gen, 
            date_time=curdate, 
            ft_status='pending'
            )
        qry.save()
        return HttpResponse(f"<script>alert('added successfully');window.location='/stff_chs_evi/{id}';</script>")

    return render(request,'staff_enter_foot.html')


def staff_enter_hair(request,id):
    if request.method == "POST":
        med_cor_cuti=request.POST['medcorcuti']
        diameter_med=request.POST['dia_medu']
        diameter_hair=request.POST['dia_hair']
        which_part=request.POST['which_part']
        barr=request.POST['r1']
        animal_or_human=request.POST['animalorman']
        gender=request.POST['gnd']
        qry = hair_test(
            crime_num_id=id, 
            fs_id=request.session['fs_id'], 
            hair_fiber=med_cor_cuti, 
            dia_medu=diameter_med, 
            dia_hair=diameter_hair, 
            which_part=which_part, 
            pre_barr_bodies=barr, 
            animal_or_human=animal_or_human, 
            gender=gender, 
            date_time=curdate, 
            ht_status='pending'
            )
        qry.save()
        return HttpResponse(f"<script>alert('added successfully');window.location='/stff_chs_evi/{id}';</script>")

    return render(request,'staff_enter_hair.html')



def staff_enter_teeth(request,id):
    if request.method == "POST":
        root_diver=request.POST['r1']
        appear=request.POST['r2']
        color=request.POST['r3']
        edge=request.POST['r4']
        tem_Per= request.POST['tempOrPer']
        tem= request.POST['temp_type_teeth']
        perm=request.POST['per_type_teeth']
        qry = teeth(
            crime_num_id=id, 
            fs_id=request.session['fs_id'], 
            root_diver=root_diver, 
            appear=appear, 
            color=color, 
            edge=edge, 
            teeth_ident=tem_Per, 
            temp_typ_teeth=tem, 
            per_typ_teeth=perm, 
            date_time=curdate, 
            t_status='pending'
            )
        qry.save()
        return HttpResponse(f"<script>alert('added successfully');window.location='/stff_chs_evi/{id}';</script>")

    return render(request,'staff_enter_teeth.html')

def staff_enter_postmortem_changes(request,id):
    if request.method == "POST":
        temperature=request.POST['temper']
        #change_in_eye=request.form['']
        livor_mortis=request.POST['staining']
        degr=request.POST['rb']
        death_hors=request.POST['death_hrs']
        deg_time=request.POST['dgTime']
        qry = post_mortem(
            crime_num_id=id, 
            fs_id=request.session['fs_id'], 
            body_temp=temperature, 
            changes_in_eye='0', 
            livor_mortis=livor_mortis, 
            degradation=degr, 
            time_snc_death_in_hrs=death_hors, 
            degradation_time=deg_time, 
            date_time=curdate, 
            pm_status='pending'
            )
        qry.save()
        return HttpResponse(f"<script>alert('added successfully');window.location='/stff_evi_btn/{id}';</script>")

    return render(request,'staff_enter_postmortem_changes.html')



def digitalevi(request,id):
    if request.method == "POST":
        ad=request.FILES['ad']
        vd=request.FILES['vd']


        fs=FileSystemStorage()
        fns=fs.save(ad.name,ad)
        
        fs1=FileSystemStorage()
        fns1=fs.save(vd.name,vd)
        
        
        qry = video_audio(
            crime_num_id=id, 
            fs_id=request.session['fs_id'], 
            audio=fns, 
            video=fns1, 
            
            date_time=curdate, 
            va_status='pending'
            )
        qry.save()
        return HttpResponse(f"<script>alert('added successfully');window.location='/stff_view_allocated_cases';</script>")

    return render(request,'staff_enter_digital_evidence.html')





def complete(request, id):
    # Get the first record from the QuerySet
    qq = assign_staff.objects.get(crime_num_id=id,fs_id=request.session['fs_id'])

    qq.status = 'COLLECTION COMPLETED'
    qq.save()  # Save the updated status

    # Update the status in the crime table
    q = crime.objects.get(id=id)
    q.status = 'COLLECTION COMPLETED'
    q.save()

    # Return success message
    return HttpResponse("<script>alert('Completed successfully');window.location='/stff_view_allocated_cases';</script>")


def complete_coll(request, id):
    # Get the first record from the QuerySet
    qq = assign_staff.objects.get(crime_num_id=id,fs_id=request.session['fs_id'])

    qq.status = 'EXAMINATION COMPLETED'
    qq.save()  # Save the updated status

    # Update the status in the crime table
    q = crime.objects.get(id=id)
    q.status = 'EXAMINATION COMPLETED'
    q.save()

    # Return success message
    return HttpResponse("<script>alert('Completed successfully');window.location='/stff_view_allocated_cases';</script>")


def staff_evi_verify(request, id):
    q=video_audio.objects.filter(crime_num_id=id)
    
    
    
    if request.method == "POST":
        if 'verify_evi' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_view_evi/{id}';</script>")
        if 'verify_digievi' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_verify_digital_evidence/{id}';</script>")

    return render(request, 'staff_evi_verify.html',{'q':q})


def staff_view_evi(request, id):
    
    q1 = fingerprint.objects.filter(crime_num_id=id)
    q2 = footprint.objects.filter(crime_num_id=id)
    q3 = hair_test.objects.filter(crime_num_id=id)
    q4 = teeth.objects.filter(crime_num_id=id)
    q5 = post_mortem.objects.filter(crime_num_id=id)
    if request.method == "POST":

        if 'verify_fing' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_verify_fing/{id}';</script>")
        if 'verify_foot' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_verify_foot/{id}';</script>")
        if 'verify_hair' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_verify_hair/{id}';</script>")
        if 'verify_teeth' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_verify_teeth/{id}';</script>")
        if 'verify_post_mortem' in request.POST:
            return HttpResponse(f"<script>window.location='/staff_verify_post_mortem/{id}';</script>")

    # Make sure q1 is defined when rendering
    return render(request,'staff_view_evi.html',{'q1':q1,'q2':q2,'q3':q3,'q4':q4,'q5':q5})



def staff_verify_fing(request,id):
    q=fingerprint.objects.filter(crime_num_id=id)
    return render(request,'staff_verify_fing.html',{'q':q})


def verify_fing(request, id):
    cid=id

    # Get the first record from the QuerySet
    qq = fingerprint.objects.filter(crime_num_id=id)
    if qq:
        d=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        id=web3.eth.get_block_number()
        message = contract.functions.add_fingerprint(int(id),int(cid),int(request.session['fs_id']),str(qq[0].pattern),str(qq[0].ref_point),str(qq[0].met_of_coll),str(qq[0].add_info),str(qq[0].image),d).transact()
        qq[0].f_status='verified'
        qq[0].save()

    
    return HttpResponse(f"<script>alert('Verified successfully');window.location='/staff_view_evi/{cid}';</script>")

def staff_verify_foot(request,id):
    q=footprint.objects.filter(crime_num_id=id)
    return render(request,'staff_verify_foot.html',{'q':q})

def verify_foot(request, id):
    cid=id
    # Get the first record from the QuerySet
    qq = footprint.objects.get(crime_num_id=id)
    if qq:
        d=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        id=web3.eth.get_block_number()
        message = contract.functions.add_footprint(int(id),int(cid),int(request.session['fs_id']),qq.left_len,qq.left_width,qq.right_len,qq.right_width,qq.add_info,qq.height,qq.gender,d).transact()

        qq.ft_status='verified'
        qq.save()

    
    return HttpResponse(f"<script>alert('Verified successfully');window.location='/staff_view_evi/{cid}';</script>")

		
def staff_verify_hair(request,id):
    q=hair_test.objects.filter(crime_num_id=id)

    return render(request,'staff_verify_hair.html',{'q':q})

def verify_hair(request, id):
    cid=id
    # Get the first record from the QuerySet
    qq = hair_test.objects.get(crime_num_id=id)
    if qq:
        d=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        id=web3.eth.get_block_number()
        message = contract.functions.add_hairtest(int(id),int(cid),int(request.session['fs_id']),qq.hair_fiber,qq.dia_medu,qq.dia_hair,qq.which_part,qq.pre_barr_bodies,qq.animal_or_human,qq.gender).transact()
        qq.ht_status='verified'
        qq.save()

    
    return HttpResponse(f"<script>alert('Verified successfully');window.location='/staff_view_evi/{cid}';</script>")



def staff_verify_teeth(request,id):
    q=teeth.objects.filter(crime_num_id=id)
    return render(request,'staff_verify_teeth.html',{'q':q})

def verify_teeth(request, id):
    cid=id
    # Get the first record from the QuerySet
    qq = teeth.objects.get(crime_num_id=id)
    if qq:
        d=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        id=web3.eth.get_block_number()
        message = contract.functions.add_teeth(int(id),int(cid),int(request.session['fs_id']),qq.root_diver,qq.appear,qq.color,qq.edge,qq.teeth_ident,qq.temp_typ_teeth,qq.per_typ_teeth,d).transact()

        qq.t_status='verified'
        qq.save()


    
    return HttpResponse(f"<script>alert('Verified successfully');window.location='/staff_view_evi/{cid}';</script>")

def staff_verify_post_mortem(request,id):
    q=post_mortem.objects.filter(crime_num_id=id)
    return render(request,'staff_verify_post_moterm.html',{'q':q})

def verify_post_mortem(request,id):
    cid=id
    # Get the first record from the QuerySet
    qq = post_mortem.objects.get(crime_num_id=id)
    if qq:
        d=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        id=web3.eth.get_block_number()
        
        message = contract.functions.add_post_mortem(int(id),int(cid),int(request.session['fs_id']),qq.body_temp,qq.changes_in_eye,qq.livor_mortis,qq.degradation,qq.time_snc_death_in_hrs,qq.degradation_time,d).transact()

        qq.pm_status='verified'
        qq.save()

    
    return HttpResponse(f"<script>alert('Verified successfully');window.location='/staff_view_evi/{cid}';</script>")


def staff_verify_digital_evidence(request,id):
    q=video_audio.objects.filter(crime_num_id=id)
    return render(request,'staff_verify_digital_evidence.html',{'q':q})

def verify_digital_evi(request, id):
    cid=id
    # Get the first record from the QuerySet
    qq = video_audio.objects.get(crime_num_id=id)
    if qq:
        d=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        id=web3.eth.get_block_number()
        message = contract.functions.add_video_audio(int(id),int(cid),int(request.session['fs_id']),qq.audio,qq.video,d).transact()
        qq.va_status='pending'
        qq.save()

    
    return HttpResponse(f"<script>alert('Verified successfully');window.location='/staff_view_evi/{cid}';</script>")




def staff_report(request,case_num):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    data = {}

    # q1 = crime.objects.filter(station_num_id=request.session['p_id'])
    q1 = assign_staff.objects.filter(fs_id=request.session['fs_id'],crime_num_id=case_num)
    if q1:
        crime_nums = case_num
        cno=q1[0].crime_num.case_num
        # ///////////////////////////////////////fetching values from block///////////////////////

        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_fingerprint(uint256,uint256,uint256,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(case_num):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        qq = res
        print("/////////", res)

        if res:
            qc = fingerprint.objects.get(f_status='verified', crime_num=case_num)
        
        # ////////////////////////////////fingerprint-end////////////////////////////////////////////

        # ////////////////////////////////footprint////////////////////////////////////////////////
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_footprint(uint256,uint256,uint256,string,string,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(crime_nums):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        q1 = res
        print("/////////", res)

        # ////////////////////////////////hair-test////////////////////////////////////////////////
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_hairtest(uint256,uint256,uint256,string,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(crime_nums):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        q2 = res
        print("/////////", res)

        # ////////////////////////////////teeth////////////////////////////////////////////////
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_teeth(uint256,uint256,uint256,string,string,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(crime_nums):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        q3 = res

        # ////////////////////////////////post_mortem////////////////////////////////////////////////
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_post_mortem(uint256,uint256,uint256,string,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(crime_nums):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        q4 = res
        print("/////////", res)

        # ///////////////////////////////////////fetching values from block--end///////////////////////

        return render(request, 'staff_report.html', {'cno': cno,'q': qq, 'q1': q1, 'q2': q2, 'q3': q3, 'q4': q4})
    


def police_home(request):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    
    return render(request,'police_home.html')


def add_crime(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    
    sns=request.session['sn']

    if request.method == "POST":
        firstname=request.POST['fname']
        lastname=request.POST['lname']
        designation=request.POST['desi']
        case_num=request.POST['case_num']
        ty_crime=request.POST['crime']
        lat=request.POST['latit']
        lon=request.POST['longi']
        q=crime.objects.filter(case_num=case_num)
        if q:
            return HttpResponse("<script>alert('crime is already registered');window.location='/add_crime';</script>")

        else:
            
            qry = crime(
                station_num_id=request.session['p_id'], 
                fname=firstname, 
                lname=lastname, 
                designation=designation, 
                case_num=case_num, 
                type_of_crime=ty_crime, 
                latitude=lat, 
                longitude=lon, 
                date=curdate, 
                status='pending'
                )
            qry.save()
            
            return HttpResponse("<script>alert('Added successfully');window.location='/add_crime';</script>")

    return render(request,'police_add_crime.html',{'sns':sns})


def view_crime(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    
    q=crime.objects.filter( station_num_id=request.session['p_id'])
    return render(request,'police_view_crime.html',{'q':q})




def court_home(request):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    
    return render(request,'court_home.html')



def crt_req_evi(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    
    c_id=request.session['c_id']

    if request.method == "POST":
        cas_no=request.POST['cas_no']
        print("----cas_no-----------",cas_no)

        q1=crime.objects.filter(case_num=cas_no)
        
        print("---------------",q1)
        if q1:
            crime_id=q1[0].id
            q=request_evidence.objects.filter(crime_num_id=crime_id)
            if q:
                return HttpResponse("<script>alert('Already Sended');window.location='/crt_req_evi';</script>")


            else:
                
                lgs = request_evidence(status='pending',rejection_reason='pending',crime_num_id=crime_id, court_id=c_id)
                lgs.save()
            
                return HttpResponse("<script>alert('Accepted Successfully');window.location='/crt_req_evi';</script>")
        else:
            return HttpResponse("<script>alert('invaild case number');window.location='/crt_req_evi';</script>")
  
        
        
    return render(request,'court_req_eveidence.html')


def crt_view_request(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
         
    data={}
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_request_evidence(uint256,uint256,uint256,string,string)>":
                if int(decoded_input[1]['court_id']) == int(request.session['c_id']):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    
    data['view'] = res  # Correct the indentation here
    if res:
        cid=res[0]['case_num']
        court_id=res[0]['court_id']
    print("========================",court_id)

    print("====================case====",cid)
    qqqq=crime.objects.filter(id=cid)
    if qqqq:
        for i in qqqq:
            print("00000000000000000",qqqq[0].case_num)
    print("========================",data['view'])
    
    qs=request_evidence.objects.filter(crime_num_id=cid)
    # rr=qs.rejection_reason
    # return render(request, 'crt_view_request.html',{'q':data['view'],'cno':qqqq[0].case_num,'cid':cid,'rr':rr})  # Ensure consistent indentation here
    return render(request, 'crt_view_request.html',{'q':data['view'],'cno':qqqq[0].case_num,'cid':cid})  # Ensure consistent indentation here
    

# ///////////////////////////////////////fetching values from block///////////////////////
def admin_evidence_report(request,case_num):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    data = {}

    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions

    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_fingerprint(uint256,uint256,uint256,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(case_num):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    qq = res
    print("/////////", res)

    qc = fingerprint.objects.filter (f_status='verified',crime_num_id=case_num)
    if qc:
        cno = qc[0 ].crime_num.case_num
        print("----------------------------",cno)

    # ////////////////////////////////footprint////////////////////////////////////////////////
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_footprint(uint256,uint256,uint256,string,string,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(case_num):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    q1 = res
    print("/////////", res)

    # ////////////////////////////////hair-test////////////////////////////////////////////////
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_hairtest(uint256,uint256,uint256,string,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(case_num):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    q2 = res
    print("/////////", res)

    # ////////////////////////////////teeth////////////////////////////////////////////////
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_teeth(uint256,uint256,uint256,string,string,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(case_num):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    q3 = res

    # ////////////////////////////////post_mortem////////////////////////////////////////////////
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_post_mortem(uint256,uint256,uint256,string,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(case_num):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    q4 = res
    print("/////////", res)

    return render(request, 'admin_evidence_report.html', {'cno':cno,'q': qq, 'q1': q1, 'q2': q2, 'q3': q3, 'q4': q4})
# ///////////////////////////////////////fetching values from block--end///////////////////////

def police_report(request,case_num):
    
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You havent logged in yet...!');window.location='login'</script>")
    data = {}

    q1 = crime.objects.filter(station_num_id=request.session['p_id'],id=case_num)
    if q1:
        crime_num = q1[0].id
        cno=q1[0].case_num
        # ///////////////////////////////////////fetching values from block///////////////////////

        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_fingerprint(uint256,uint256,uint256,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(crime_num):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        qq = res
        print("/////////", res)

        if res:
            qc = fingerprint.objects.get(f_status='verified', crime_num_id=crime_num)
        
        # ////////////////////////////////fingerprint-end////////////////////////////////////////////

        # ////////////////////////////////footprint////////////////////////////////////////////////
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_footprint(uint256,uint256,uint256,string,string,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(crime_num):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        q1 = res
        print("/////////", res)

        # ////////////////////////////////hair-test////////////////////////////////////////////////
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_hairtest(uint256,uint256,uint256,string,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(crime_num):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        q2 = res
        print("/////////", res)

        # ////////////////////////////////teeth////////////////////////////////////////////////
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_teeth(uint256,uint256,uint256,string,string,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(crime_num):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        q3 = res

        # ////////////////////////////////post_mortem////////////////////////////////////////////////
        with open(compiled_contract_path) as file:
            contract_json = json.load(file)  # load contract info as JSON
            contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
        blocknumber = web3.eth.get_block_number()
        res = []
        try:
            for i in range(blocknumber, 0, -1):
                a = web3.eth.get_transaction_by_block(i, 0)
                decoded_input = contract.decode_function_input(a['input'])
                print(decoded_input)
                if str(decoded_input[0]) == "<Function add_post_mortem(uint256,uint256,uint256,string,string,string,string,string,string,string)>":
                    if int(decoded_input[1]['crime_no']) == int(crime_num):
                        res.append(decoded_input[1])
        except Exception as e:
            print("", e)
        q4 = res
        print("/////////", res)

        # ///////////////////////////////////////fetching values from block--end///////////////////////

        return render(request, 'police_report.html', {'cno': cno,'q': qq, 'q1': q1, 'q2': q2, 'q3': q3, 'q4': q4})



def crt_view_evidences(request, id):
    data = {}
    q = request_evidence.objects.get(crime_num_id=id)
    if q:
        cno=q.crime_num.case_num
    
    # ///////////////////////////////////////fetching values from block///////////////////////
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_fingerprint(uint256,uint256,uint256,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(id):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    
    qq = res
    print("/////////", res)

    if res:
        qc = fingerprint.objects.get(f_status='verified', crime_num_id=id)
        
    # ////////////////////////////////fingerprint-end////////////////////////////////////////////

    # ////////////////////////////////footprint////////////////////////////////////////////////
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_footprint(uint256,uint256,uint256,string,string,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(id):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    
    q1 = res
    print("/////////", res)

    # ////////////////////////////////hair-test////////////////////////////////////////////////
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_hairtest(uint256,uint256,uint256,string,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(id):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    
    q2 = res
    print("/////////", res)

    # ////////////////////////////////teeth////////////////////////////////////////////////
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_teeth(uint256,uint256,uint256,string,string,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(id):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    
    q3 = res

    # ////////////////////////////////post_mortem////////////////////////////////////////////////
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    blocknumber = web3.eth.get_block_number()
    res = []
    
    try:
        for i in range(blocknumber, 0, -1):
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input)
            if str(decoded_input[0]) == "<Function add_post_mortem(uint256,uint256,uint256,string,string,string,string,string,string,string)>":
                if int(decoded_input[1]['crime_no']) == int(id):
                    res.append(decoded_input[1])
    except Exception as e:
        print("", e)
    
    q4 = res
    print("/////////", res)

    # ///////////////////////////////////////fetching values from block--end///////////////////////

    return render(request, 'crt_view_evidences.html', {'cno': cno, 'q': qq, 'q1': q1, 'q2': q2, 'q3': q3, 'q4': q4})


			
# ++++++++++++++++++++++++++++
from django.http import HttpResponse, JsonResponse
from django.db.models import Q


def get_response(user_message):
    # No need for '%' signs, icontains already does the job
    msg = user_message
    print("Searching for:", msg)
    
    # Perform the query, filtering based on the 'question' field containing the msg
    q = Basic.objects.filter(question__icontains=msg)
    print("Query result: ", q)  # Print the QuerySet to inspect the result

    # If the QuerySet is not empty, return the first answer found
    if q.exists():
        print("Answer found:", q[0].answer)
        return q[0].answer  # Assuming `answer` is a field on the `Basic` model
    
    # If no match is found, return a default response
    return "Sorry, I don't have an answer for that."
# def get_response(user_message):
#     msg="%"+user_message+"%"
#     q=Basic.objects.filter(question__icontains=msg).first()
#     if q:
#         print(q)
#         return q[0]['answer']


def chatsession(request):
    data = {}
    request.session['login_id'] = 1
    lid = request.session['login_id']
    data['lid'] = lid

    try:
        # Retrieve the message from the POST request
        message = request.POST['message']  # Use POST instead of form
        response_text = get_response(message)
        print(response_text,"========================")
        
        # Save the user message and system response to the database
        Chat.objects.create(sender=lid, receiver=0, message=message)  # sender sends a message
        Chat.objects.create(sender=0, receiver=lid, message=response_text)  # system responds to the user
        
    except Exception as e:
        print(e)
    
    # Fetch the chat messages from the database
    q = Chat.objects.filter(
        Q(sender=lid, receiver=0) | Q(sender=0, receiver=lid)
    ).order_by('id')
    print(q, "=============================")

    ress = []
    for i in q:
        try:
            print(i, "=============================")
            ress.append(str(i['sender']))
            ress.append(str(i['receiver']))
            ress.append(str(i['message']))
        except:
            pass
    
    # Combine the message data into a single string and return as JSON
    ress = ','.join(ress)
    
    # Return the response as JSON using Django's JsonResponse
    return JsonResponse({"messages": ress}, status=200)
from django.db.models import Q, Value
from django.db.models.functions import Concat


def student_chat(request):
    data = {}
    try:
        # Get the login ID from the session
        lid = 1
        data['lid'] = lid  # Pass login ID to the context

        if 'send' in request.POST:  # Check if 'send' button was pressed
            # Get the message sent by the user
            message = request.POST['msg']
            
            # Generate an automated response
            response_text = get_response(message)
            print(response_text)

            # Save both the user message and the response in the database
            Chat.objects.create(sender=lid, receiver=0, message=message)  # sender sends a message
            Chat.objects.create(sender=0, receiver=lid, message=response_text)  # system responds to the user

            # Return the response in JSON format
            return JsonResponse({"status": "success", "response": response_text})

        chat_messages = Chat.objects.filter(
                Q(sender=lid, receiver=0) | Q(sender=0, receiver=lid)
            ).order_by('created_at')  # Adjust field name based on your model (e.g., `created_at`)

            # Add the messages to the context for rendering in the template
        data['messages'] = chat_messages


    except Exception as e:
        print(e)  # Log the error for debugging

    # Render the chat page with the chat data
    return render(request, "student_chat.html", context=data)  # Corrected `context` keyword argument



