"""forensic_evidence URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    
    #   # This will render the chatbot page
    # path('chatbot/', views.chatbot_view, name='chatbot'),
    
    # # This will handle the chatbot's message requests
    # # path('chatbot/message/', views.chatbot_message, name='chatbot_message'),
    # # path('/chatbot/chmessage/', views.chatbot_message, name='chatbot_message'),
    # path('chatbot/chmessage/', views.chatbot_message, name='chatbot_message'),
    path('',views.index),
    path('login',views.loginss),
    path('logout',views.logout),
    path('police_registration',views.police_registration),
    path('court_registration',views.court_registration),
    path('admin_home',views.admin_home),
    path('admin_add_forensic_staff',views.admin_add_forensic_staff),
    path('admin_view_police',views.admin_view_police),
    path('admin_delete_police/<login_id>',views.admin_delete_police),
    path('admin_view_court',views.admin_view_court),
    path('admin_delete_court/<login_id>',views.admin_delete_court),

    path('admin_view_staff',views.admin_view_staff),
    
    
    path('admin_delete_staff/<login_id>',views.admin_delete_staff),
    path('admin_delete_court/<id>',views.admin_delete_court),

    path('admin_view_crime',views.admin_view_crime),
    path('admin_assign_staff_for_examination/<id>',views.admin_assign_staff_for_examination),
    path('admin_assign_staff_for_collection/<id>',views.admin_assign_staff_for_collection),
    path('admin_view_evi_req',views.admin_view_evi_req),
    path('admin_accept_court_req/<id>',views.admin_accept_court_req),
    path('admin_reject_court_req/<id>',views.admin_reject_court_req),



    path('staff_home',views.staff_home),
    path('staff_profile_updation',views.staff_profile_updation),
    path('staff_add_attendance',views.staff_add_attendance),
    path('staff_view_case',views.staff_view_case),
    path('stff_view_allocated_cases',views.stff_view_allocated_cases),
    path('stff_evi_btn/<id>',views.stff_evi_btn),
    path('stff_chs_evi/<id>',views.stff_chs_evi),

    path('staff_enter_fin/<id>',views.staff_enter_fin),
    path('staff_enter_foot/<id>',views.staff_enter_foot),
    path('staff_enter_hair/<id>',views.staff_enter_hair),
    path('staff_enter_teeth/<id>',views.staff_enter_teeth),
    path('staff_enter_postmortem_changes/<id>',views.staff_enter_postmortem_changes),
    path('digitalevi/<id>',views.digitalevi),
    path('complete/<id>',views.complete),
    path('complete_coll/<id>',views.complete_coll),
    
    
    
    path('staff_evi_verify/<id>',views.staff_evi_verify),
    path('staff_view_evi/<id>',views.staff_view_evi),

    path('staff_verify_fing/<id>',views.staff_verify_fing),
    path('staff_verify_foot/<id>',views.staff_verify_foot),
    path('staff_verify_hair/<id>',views.staff_verify_hair),
    path('staff_verify_teeth/<id>',views.staff_verify_teeth),
    path('staff_verify_post_mortem/<id>',views.staff_verify_post_mortem),
    path('staff_verify_digital_evidence/<id>',views.staff_verify_digital_evidence),
    path('staff_report/<case_num>',views.staff_report),



    path('verify_post_mortem/<id>',views.verify_post_mortem),
    path('verify_teeth/<id>',views.verify_teeth),
    path('verify_hair/<id>',views.verify_hair),
    path('verify_foot/<id>',views.verify_foot),

    path('verify_fing/<id>',views.verify_fing),

    path('police_home',views.police_home),
    path('add_crime',views.add_crime),
    path('view_crime',views.view_crime),
    
    path('court_home',views.court_home),
    path('crt_req_evi',views.crt_req_evi),

    path('crt_view_request',views.crt_view_request),

    path('admin_evidence_report/<case_num>',views.admin_evidence_report),
    path('police_report/<case_num>',views.police_report),
    path('crt_view_evidences/<id>',views.crt_view_evidences),
    # path('user_chat/',views.user_chat),
    # path('user_viewmsg',views.user_viewmsg),
    # path('user_insert_chat/<msg>',views.user_insert_chat),



    path('student_chat/', views.student_chat),


    path('student_chat/chatsession/', views.chatsession),
    # path('chatsession', views.chatsession),
    path('otp_for_forgot_password',views.otp_for_forgot_password),
    path('change_password_on_forgot_password',views.change_password_on_forgot_password),

    path('forgot_password/',views.forgot_password),
    path("otp_post_forgot/",views.otp_post_forgot),
    
    path('otp_entering_page',views.otp_entering_page),

    

]



