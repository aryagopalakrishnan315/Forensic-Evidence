from django.db import models

# Create your models here.
class login(models.Model):
    usernames=models.CharField(max_length=225)
    password=models.CharField(max_length=225)
    usertype=models.CharField(max_length=225) 



class forensic_staff(models.Model):
    login=models.ForeignKey(login,on_delete=models.CASCADE)
    fname=models.CharField(max_length=225)
    lname=models.CharField(max_length=225)
    gender=models.CharField(max_length=225)
    dob=models.CharField(max_length=225)
    state=models.CharField(max_length=225)
    district=models.CharField(max_length=225)
    city=models.CharField(max_length=225)
    address=models.CharField(max_length=225)
    pincode=models.CharField(max_length=225)
    phone=models.CharField(max_length=225)
    alt_phone=models.CharField(max_length=225)
    email=models.CharField(max_length=225)
    doj=models.CharField(max_length=225)
    photo=models.CharField(max_length=225)


class court(models.Model):
    login=models.ForeignKey(login,on_delete=models.CASCADE)
    crt_reg_num=models.CharField(max_length=225)
    c_name=models.CharField(max_length=225)
    ty_crt=models.CharField(max_length=225)
    state=models.CharField(max_length=225)
    district=models.CharField(max_length=225)
    address=models.CharField(max_length=225)
    pincode=models.CharField(max_length=225)
    phone1=models.CharField(max_length=225)
    phone2=models.CharField(max_length=225)
    officer_name=models.CharField(max_length=225)

class police_station(models.Model):
    login=models.ForeignKey(login,on_delete=models.CASCADE)
    st_reg_num=models.CharField(max_length=225)
    zone=models.CharField(max_length=225)
    district=models.CharField(max_length=225)
    city=models.CharField(max_length=225)
    pincode=models.CharField(max_length=225)
    station_name=models.CharField(max_length=225)
    address=models.CharField(max_length=225)
    email=models.CharField(max_length=225)
    phone=models.CharField(max_length=225)
    alt_phone=models.CharField(max_length=225)


class crime(models.Model):
    station_num=models.ForeignKey(police_station,on_delete=models.CASCADE)
    fname=models.CharField(max_length=225)
    lname=models.CharField(max_length=225)
    designation=models.CharField(max_length=225)
    case_num=models.CharField(max_length=225)
    type_of_crime=models.CharField(max_length=225)
    latitude=models.CharField(max_length=225)
    longitude=models.CharField(max_length=225)
    status=models.CharField(max_length=225)
    date=models.CharField(max_length=225)

class assign_staff(models.Model):
    crime_num=models.ForeignKey(crime,on_delete=models.CASCADE)
    fs=models.ForeignKey(forensic_staff,on_delete=models.CASCADE)
    status=models.CharField(max_length=225)
  

class attendance(models.Model):
    fs=models.ForeignKey(forensic_staff,on_delete=models.CASCADE)
    status=models.CharField(max_length=225)
    date=models.CharField(max_length=225)



class fingerprint(models.Model):
    crime_num=models.ForeignKey(crime,on_delete=models.CASCADE)
    fs=models.ForeignKey(forensic_staff,on_delete=models.CASCADE)
    pattern=models.CharField(max_length=225)
    ref_point=models.CharField(max_length=225)
    met_of_coll=models.CharField(max_length=225)
    add_info=models.CharField(max_length=225)
    image=models.CharField(max_length=225)
    date_time=models.CharField(max_length=225)
    f_status=models.CharField(max_length=225)
  
class footprint(models.Model):
    crime_num=models.ForeignKey(crime,on_delete=models.CASCADE)
    fs=models.ForeignKey(forensic_staff,on_delete=models.CASCADE)
    left_len=models.CharField(max_length=225)
    left_width=models.CharField(max_length=225)
    right_len=models.CharField(max_length=225)
    right_width=models.CharField(max_length=225)
    add_info=models.CharField(max_length=225)
    height=models.CharField(max_length=225)
    gender=models.CharField(max_length=225)
    date_time=models.CharField(max_length=225)
    ft_status=models.CharField(max_length=225)
  

class hair_test(models.Model):
    crime_num=models.ForeignKey(crime,on_delete=models.CASCADE)
    fs=models.ForeignKey(forensic_staff,on_delete=models.CASCADE)
    hair_fiber=models.CharField(max_length=225)
    dia_medu=models.CharField(max_length=225)
    dia_hair=models.CharField(max_length=225)
    which_part=models.CharField(max_length=225)
    pre_barr_bodies=models.CharField(max_length=225)
    animal_or_human=models.CharField(max_length=225)
    gender=models.CharField(max_length=225)
    date_time=models.CharField(max_length=225)
    ht_status=models.CharField(max_length=225)
  


class post_mortem(models.Model):
    crime_num=models.ForeignKey(crime,on_delete=models.CASCADE)
    fs=models.ForeignKey(forensic_staff,on_delete=models.CASCADE)
    body_temp=models.CharField(max_length=225)
    changes_in_eye=models.CharField(max_length=225)
    livor_mortis=models.CharField(max_length=225)
    degradation=models.CharField(max_length=225)
    time_snc_death_in_hrs=models.CharField(max_length=225)
    degradation_time=models.CharField(max_length=225)
    date_time=models.CharField(max_length=225)
    pm_status=models.CharField(max_length=225)
  

class request_evidence(models.Model):
    crime_num=models.ForeignKey(crime,on_delete=models.CASCADE)
    court=models.ForeignKey(court,on_delete=models.CASCADE)
    status=models.CharField(max_length=225)
    rejection_reason=models.CharField(max_length=225)
  
class teeth(models.Model):
    crime_num=models.ForeignKey(crime,on_delete=models.CASCADE)
    fs=models.ForeignKey(forensic_staff,on_delete=models.CASCADE)
    root_diver=models.CharField(max_length=225)
    appear=models.CharField(max_length=225)
    color=models.CharField(max_length=225)
    edge=models.CharField(max_length=225)
    teeth_ident=models.CharField(max_length=225)
    temp_typ_teeth=models.CharField(max_length=225)
    per_typ_teeth=models.CharField(max_length=225)
    date_time=models.CharField(max_length=225)
    t_status=models.CharField(max_length=225)
  

class video_audio(models.Model):
    
    
    
    
    crime_num=models.ForeignKey(crime,on_delete=models.CASCADE)
    fs=models.ForeignKey(forensic_staff,on_delete=models.CASCADE)
    audio=models.CharField(max_length=5000)
    video=models.CharField(max_length=5000)
    date_time=models.CharField(max_length=225)
    va_status=models.CharField(max_length=225)





class chats(models.Model):
    from_id = models.IntegerField()
    to_id = models.IntegerField()
    message = models.CharField(max_length=225)
    date_time = models.CharField(max_length=225)
    

class Chat(models.Model):
    sender = models.IntegerField()
    receiver = models.IntegerField()
    message = models.TextField()
    created_at = models.DateField(auto_now_add=True)
    
    
class Basic(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()