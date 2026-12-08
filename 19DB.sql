/*
SQLyog Community v13.1.6 (64 bit)
MySQL - 5.7.9 : Database - django_forensic
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`django_forensic` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `django_forensic`;

/*Table structure for table `auth_group` */

DROP TABLE IF EXISTS `auth_group`;

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `auth_group` */

/*Table structure for table `auth_group_permissions` */

DROP TABLE IF EXISTS `auth_group_permissions`;

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissions_group_id_b120cbf9` (`group_id`),
  KEY `auth_group_permissions_permission_id_84c5c92e` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `auth_group_permissions` */

/*Table structure for table `auth_permission` */

DROP TABLE IF EXISTS `auth_permission`;

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  KEY `auth_permission_content_type_id_2f476e4b` (`content_type_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `auth_permission` */

/*Table structure for table `auth_user` */

DROP TABLE IF EXISTS `auth_user`;

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `auth_user` */

/*Table structure for table `auth_user_groups` */

DROP TABLE IF EXISTS `auth_user_groups`;

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_user_id_6a12ed8b` (`user_id`),
  KEY `auth_user_groups_group_id_97559544` (`group_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `auth_user_groups` */

/*Table structure for table `auth_user_user_permissions` */

DROP TABLE IF EXISTS `auth_user_user_permissions`;

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permissions_user_id_a95ead1b` (`user_id`),
  KEY `auth_user_user_permissions_permission_id_1fbb5f2c` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `auth_user_user_permissions` */

/*Table structure for table `django_admin_log` */

DROP TABLE IF EXISTS `django_admin_log`;

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6` (`user_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `django_admin_log` */

/*Table structure for table `django_content_type` */

DROP TABLE IF EXISTS `django_content_type`;

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `django_content_type` */

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `django_migrations` */

/*Table structure for table `django_session` */

DROP TABLE IF EXISTS `django_session`;

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `django_session` */

insert  into `django_session`(`session_key`,`session_data`,`expire_date`) values 
('7s4w7h2ucv61r9by64zsbsfpzg6k78bx','.eJyrVsrJT1eyUsovLVHSAbEz8-IzU5SsTHWUCsAMQx2l4jygguziRIXiksSSzPw8oMK0YrCkhY5SMkRVLQBGmhZx:1tZPZ2:o7_zOLozJ3dewYSZTGpJCZEAIAX0uAE1f9wLiaW6OGY','2025-02-02 07:17:44.942225'),
('80aaxvumhrw6x5ost5npzf9x7bn191tf','eyJsb2dpbl9pZCI6NiwibG9nIjoiaW4iLCJjX2lkIjoxfQ:1tZPV6:WL_IrvZOA9jNtul6_jLfT3Ky-i0QX8ANO6AnXwsBJsY','2025-02-02 07:13:40.829968');

/*Table structure for table `forensic_assign_staff` */

DROP TABLE IF EXISTS `forensic_assign_staff`;

CREATE TABLE `forensic_assign_staff` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `status` varchar(225) NOT NULL,
  `crime_num_id` bigint(20) NOT NULL,
  `fs_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_assign_staff_crime_num_id_6300756e` (`crime_num_id`),
  KEY `forensic_assign_staff_fs_id_254b5a7a` (`fs_id`)
) ENGINE=MyISAM AUTO_INCREMENT=8 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_assign_staff` */

insert  into `forensic_assign_staff`(`id`,`status`,`crime_num_id`,`fs_id`) values 
(1,'ASSIGN STAFF FOR COLLECTION',1,1),
(2,'ASSIGN STAFF FOR EXAMINATION',1,1),
(3,'ASSIGN STAFF FOR COLLECTION',2,1),
(4,'EXAMINATION COMPLETED',2,3),
(5,'COLLECTION COMPLETED',3,3),
(6,'ASSIGN STAFF FOR EXAMINATION',3,4),
(7,'ASSIGN STAFF FOR COLLECTION',6,4);

/*Table structure for table `forensic_attendance` */

DROP TABLE IF EXISTS `forensic_attendance`;

CREATE TABLE `forensic_attendance` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `status` varchar(225) NOT NULL,
  `date` varchar(225) NOT NULL,
  `fs_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_attendance_fs_id_4e6e6b56` (`fs_id`)
) ENGINE=MyISAM AUTO_INCREMENT=8 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_attendance` */

insert  into `forensic_attendance`(`id`,`status`,`date`,`fs_id`) values 
(1,'Present','2025-01-16',1),
(2,'Present','2025-01-16',3),
(3,'Present','2025-01-16',4),
(4,'Present','2025-01-19',1),
(5,'Present','2025-01-19',3),
(6,'Present','2025-01-19',4),
(7,'Present','2025-01-19',8);

/*Table structure for table `forensic_basic` */

DROP TABLE IF EXISTS `forensic_basic`;

CREATE TABLE `forensic_basic` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `question` varchar(255) NOT NULL,
  `answer` longtext NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `forensic_basic` */

/*Table structure for table `forensic_chat` */

DROP TABLE IF EXISTS `forensic_chat`;

CREATE TABLE `forensic_chat` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `sender` int(11) NOT NULL,
  `receiver` int(11) NOT NULL,
  `message` longtext NOT NULL,
  `created_at` date NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `forensic_chat` */

/*Table structure for table `forensic_chats` */

DROP TABLE IF EXISTS `forensic_chats`;

CREATE TABLE `forensic_chats` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `from_id` bigint(20) NOT NULL,
  `to_id` bigint(20) NOT NULL,
  `message` varchar(225) NOT NULL,
  `date_time` varchar(225) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `forensic_chats` */

/*Table structure for table `forensic_court` */

DROP TABLE IF EXISTS `forensic_court`;

CREATE TABLE `forensic_court` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `crt_reg_num` varchar(225) NOT NULL,
  `c_name` varchar(225) NOT NULL,
  `ty_crt` varchar(225) NOT NULL,
  `state` varchar(225) NOT NULL,
  `district` varchar(225) NOT NULL,
  `address` varchar(225) NOT NULL,
  `pincode` varchar(225) NOT NULL,
  `phone1` varchar(225) NOT NULL,
  `phone2` varchar(225) NOT NULL,
  `officer_name` varchar(225) NOT NULL,
  `login_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_court_login_id_ccc96772` (`login_id`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_court` */

insert  into `forensic_court`(`id`,`crt_reg_num`,`c_name`,`ty_crt`,`state`,`district`,`address`,`pincode`,`phone1`,`phone2`,`officer_name`,`login_id`) values 
(1,'456','civil','MUNSIF COURT','KERALA','Thrissur','gghj','676890','9562418613','1245346789','aaaa',6);

/*Table structure for table `forensic_crime` */

DROP TABLE IF EXISTS `forensic_crime`;

CREATE TABLE `forensic_crime` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `fname` varchar(225) NOT NULL,
  `lname` varchar(225) NOT NULL,
  `designation` varchar(225) NOT NULL,
  `case_num` varchar(225) NOT NULL,
  `type_of_crime` varchar(225) NOT NULL,
  `latitude` varchar(225) NOT NULL,
  `longitude` varchar(225) NOT NULL,
  `status` varchar(225) NOT NULL,
  `date` varchar(225) NOT NULL,
  `station_num_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_crime_station_num_id_2789461b` (`station_num_id`)
) ENGINE=MyISAM AUTO_INCREMENT=7 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_crime` */

insert  into `forensic_crime`(`id`,`fname`,`lname`,`designation`,`case_num`,`type_of_crime`,`latitude`,`longitude`,`status`,`date`,`station_num_id`) values 
(1,'aysha','dilna','SI','111','MURDER','9.991901877042038','76.30360979907228','ASSIGN STAFF FOR EXAMINATION','2025-01-16',1),
(2,'faraz','pa','SI','987','MURDER','9.97979712449639','76.28392023965962','EXAMINATION COMPLETED','2025-01-16',1),
(3,'gf','gf','SP','888888884','MURDER','9.974961857928','76.28743929788716','COLLECTION COMPLETED','2025-01-16',2),
(4,'gf','gf','SI','987','MURDER','9.974961857928','76.28743929788716','pending','2025-01-16',2),
(5,'gf ','gf','CIRCLE','888888884','MURDER','9.985308561232994','76.29052920267232','pending','2025-01-16',2),
(6,'ATHIRA','A K','SI','9999','MURDER','9.988715685028335','76.2879467010498','ASSIGN STAFF FOR COLLECTION','2025-01-19',1);

/*Table structure for table `forensic_fingerprint` */

DROP TABLE IF EXISTS `forensic_fingerprint`;

CREATE TABLE `forensic_fingerprint` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `pattern` varchar(225) NOT NULL,
  `ref_point` varchar(225) NOT NULL,
  `met_of_coll` varchar(225) NOT NULL,
  `add_info` varchar(225) NOT NULL,
  `image` varchar(225) NOT NULL,
  `date_time` varchar(225) NOT NULL,
  `f_status` varchar(225) NOT NULL,
  `crime_num_id` int(11) NOT NULL,
  `fs_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_fingerprint_crime_num_id_11a297d1` (`crime_num_id`),
  KEY `forensic_fingerprint_fs_id_76de3eca` (`fs_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_fingerprint` */

insert  into `forensic_fingerprint`(`id`,`pattern`,`ref_point`,`met_of_coll`,`add_info`,`image`,`date_time`,`f_status`,`crime_num_id`,`fs_id`) values 
(1,'ARCH','BIFURCATION','GREY POWDER','						\r\n					','Screenshot 2025-01-06 134018_ps4j68G.png','2025-01-16','verified',2,1),
(2,'COMPOSITE','LAKE FORMATION','SILVER NITRATE SOLUTION','	nil					\r\n					','Screenshot 2025-01-06 134018_eVH9wQ0.png','2025-01-16','pending',3,3);

/*Table structure for table `forensic_footprint` */

DROP TABLE IF EXISTS `forensic_footprint`;

CREATE TABLE `forensic_footprint` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `left_len` varchar(225) NOT NULL,
  `left_width` varchar(225) NOT NULL,
  `right_len` varchar(225) NOT NULL,
  `right_width` varchar(225) NOT NULL,
  `add_info` varchar(225) NOT NULL,
  `height` varchar(225) NOT NULL,
  `gender` varchar(225) NOT NULL,
  `date_time` varchar(225) NOT NULL,
  `ft_status` varchar(225) NOT NULL,
  `crime_num_id` int(11) NOT NULL,
  `fs_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_footprint_crime_num_id_8358ac97` (`crime_num_id`),
  KEY `forensic_footprint_fs_id_f0e06033` (`fs_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_footprint` */

insert  into `forensic_footprint`(`id`,`left_len`,`left_width`,`right_len`,`right_width`,`add_info`,`height`,`gender`,`date_time`,`ft_status`,`crime_num_id`,`fs_id`) values 
(1,'17','17','9','9','nil','119','Male','2025-01-16','verified',2,1),
(2,'17','17','9','9','nil','119','Male','2025-01-16','pending',3,3),
(3,'17','17','9','9','nil','119','Male','2025-01-16','pending',3,3);

/*Table structure for table `forensic_forensic_staff` */

DROP TABLE IF EXISTS `forensic_forensic_staff`;

CREATE TABLE `forensic_forensic_staff` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `fname` varchar(225) NOT NULL,
  `lname` varchar(225) NOT NULL,
  `gender` varchar(225) NOT NULL,
  `dob` varchar(225) NOT NULL,
  `state` varchar(225) NOT NULL,
  `district` varchar(225) NOT NULL,
  `city` varchar(225) NOT NULL,
  `address` varchar(225) NOT NULL,
  `pincode` varchar(225) NOT NULL,
  `phone` varchar(225) NOT NULL,
  `alt_phone` varchar(225) NOT NULL,
  `email` varchar(225) NOT NULL,
  `doj` varchar(225) NOT NULL,
  `photo` varchar(225) NOT NULL,
  `login_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_forensic_staff_login_id_d2730f7e` (`login_id`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_forensic_staff` */

insert  into `forensic_forensic_staff`(`id`,`fname`,`lname`,`gender`,`dob`,`state`,`district`,`city`,`address`,`pincode`,`phone`,`alt_phone`,`email`,`doj`,`photo`,`login_id`) values 
(1,'faraz','pa','MALE','2001-03-06','KERALA','THIRUVANANTHAPURAM','chittilappilly','				   xyz\r\n			','680976','9633916860','9534534242','anua48843@gmail.com','2023-06-12','Screenshot 2025-01-06 135653_dUQS5LI.png',2),
(2,'faraz','pa','MALE','2001-03-06','KERALA','THIRUVANANTHAPURAM','chittilappilly','xyz','680976','9633916860','9534534242','anua48843@gmail.com','2023-06-12','Screenshot 2025-01-06 124138_fZ7TiF4.png',3),
(3,'Ananya','ms','FEMALE','1999-10-12','KERALA','THRISSUR','chittilappilly','xyz','680976','9633916860','4569876646','anua48843@gmail.com','2025-01-01','Screenshot 2025-01-06 124220.png',4),
(4,'Dilna','s','FEMALE','2025-01-29','KERALA','THIRUVANANTHAPURAM','gkhh','ggg','788888','8686686886','9526796507','anaswara@iesce.info','2025-01-31','mohammed ziyaan (2).pdf',8),
(5,'zzz','zz','MALE','2025-01-02','KERALA','THIRUVANANTHAPURAM','chittilappilly','MUDATHOLY(H)','676890','8686686886','9526796507','anaswara@123','2025-01-15','Screenshot 2024-11-03 114547.png',9),
(6,'ss','dd','MALE','2025-01-31','KERALA','THIRUVANANTHAPURAM','chittilappilly','MUDATHOLY(H)','676890','8686686886','9526796507','anaswara@123','2025-01-22','Screenshot 2024-11-03 114547_ldDYtTo.png',10),
(7,'ss','dd','MALE','2025-01-02','KERALA','THIRUVANANTHAPURAM','chittilappilly','MUDATHOLY(H)','676890','8686686886','9526796507','anaswara@123','2025-01-09','Screenshot 2024-11-08 113916.png',11),
(8,'aysha','dilna','MALE','2018-06-19','KERALA','THIRUVANANTHAPURAM','chittilappilly','MUDATHOLY(H)','676890','8686686886','9526796507','ziyaan8132@gmail.com','2024-01-03','Screenshot 2024-11-03 213215.png',12);

/*Table structure for table `forensic_hair_test` */

DROP TABLE IF EXISTS `forensic_hair_test`;

CREATE TABLE `forensic_hair_test` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `hair_fiber` varchar(225) NOT NULL,
  `dia_medu` varchar(225) NOT NULL,
  `dia_hair` varchar(225) NOT NULL,
  `which_part` varchar(225) NOT NULL,
  `pre_barr_bodies` varchar(225) NOT NULL,
  `animal_or_human` varchar(225) NOT NULL,
  `gender` varchar(225) NOT NULL,
  `date_time` varchar(225) NOT NULL,
  `ht_status` varchar(225) NOT NULL,
  `crime_num_id` int(11) NOT NULL,
  `fs_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_hair_test_crime_num_id_3ba2a278` (`crime_num_id`),
  KEY `forensic_hair_test_fs_id_35a3f02e` (`fs_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_hair_test` */

insert  into `forensic_hair_test`(`id`,`hair_fiber`,`dia_medu`,`dia_hair`,`which_part`,`pre_barr_bodies`,`animal_or_human`,`gender`,`date_time`,`ht_status`,`crime_num_id`,`fs_id`) values 
(1,'Hair','2','0,3','HAIR ON SCALP','yes','animal hair','FEMALE','2025-01-16','verified',1,1),
(2,'Hair','2','0,3','SELECT','yes','animal hair','FEMALE','2025-01-16','pending',1,1);

/*Table structure for table `forensic_login` */

DROP TABLE IF EXISTS `forensic_login`;

CREATE TABLE `forensic_login` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `usernames` varchar(225) NOT NULL,
  `password` varchar(225) NOT NULL,
  `usertype` varchar(225) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=13 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_login` */

insert  into `forensic_login`(`id`,`usernames`,`password`,`usertype`) values 
(1,'admin','admin','admin'),
(2,'770726','2001-03-06','FORENSIC STAFF'),
(3,'','',''),
(4,'137050','1999-10-12','FORENSIC STAFF'),
(5,'po','po','POLICE'),
(6,'ziyaan','Ziyaan123','COURT'),
(7,'Appu','Appu','POLICE'),
(8,'702150','2025-01-29','FORENSIC STAFF'),
(9,'482435','2025-01-02','FORENSIC STAFF'),
(10,'6391','2025-01-31','FORENSIC STAFF'),
(11,'585246','2025-01-02','FORENSIC STAFF'),
(12,'927398','2018-06-19','FORENSIC STAFF');

/*Table structure for table `forensic_police_station` */

DROP TABLE IF EXISTS `forensic_police_station`;

CREATE TABLE `forensic_police_station` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `st_reg_num` varchar(225) NOT NULL,
  `zone` varchar(225) NOT NULL,
  `district` varchar(225) NOT NULL,
  `city` varchar(225) NOT NULL,
  `pincode` varchar(225) NOT NULL,
  `station_name` varchar(225) NOT NULL,
  `address` varchar(225) NOT NULL,
  `email` varchar(225) NOT NULL,
  `phone` varchar(225) NOT NULL,
  `alt_phone` varchar(225) NOT NULL,
  `login_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_police_station_login_id_c8b52c2f` (`login_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_police_station` */

insert  into `forensic_police_station`(`id`,`st_reg_num`,`zone`,`district`,`city`,`pincode`,`station_name`,`address`,`email`,`phone`,`alt_phone`,`login_id`) values 
(1,'123','SOUTH ZONE','MALAPPURAM','pmna','675545','ksa station','thrissurgg','ayshadilna11@gmail.com','9633916860','9633916860',5),
(2,'2122333','NORTH ZONE','THRISSUR','chittilappilly','977997','kadavoor','bhhjhjhj','ggggh@gmail.com','1231346464','1313146464',7);

/*Table structure for table `forensic_post_mortem` */

DROP TABLE IF EXISTS `forensic_post_mortem`;

CREATE TABLE `forensic_post_mortem` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `body_temp` varchar(225) NOT NULL,
  `changes_in_eye` varchar(225) NOT NULL,
  `livor_mortis` varchar(225) NOT NULL,
  `degradation` varchar(225) NOT NULL,
  `time_snc_death_in_hrs` varchar(225) NOT NULL,
  `degradation_time` varchar(225) NOT NULL,
  `date_time` varchar(225) NOT NULL,
  `pm_status` varchar(225) NOT NULL,
  `crime_num_id` int(11) NOT NULL,
  `fs_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_post_mortem_crime_num_id_699b8233` (`crime_num_id`),
  KEY `forensic_post_mortem_fs_id_2cf8de72` (`fs_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_post_mortem` */

insert  into `forensic_post_mortem`(`id`,`body_temp`,`changes_in_eye`,`livor_mortis`,`degradation`,`time_snc_death_in_hrs`,`degradation_time`,`date_time`,`pm_status`,`crime_num_id`,`fs_id`) values 
(1,'1 c','0','INTIAL STAGE','teeth become loose','MORE THAN 36 HOURS SINCE DEATH HAPPEN','3-5 DAYS SINCE DEATH HAPPEN','2025-01-16','verified',1,1),
(2,'5','0','FINAL STAGE','teeth become loose','26HR -36 HOURS SINCE DEATH HAPPEN','3-5 DAYS SINCE DEATH HAPPEN','2025-01-16','pending',3,3);

/*Table structure for table `forensic_request_evidence` */

DROP TABLE IF EXISTS `forensic_request_evidence`;

CREATE TABLE `forensic_request_evidence` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `status` varchar(225) NOT NULL,
  `court_id` bigint(20) NOT NULL,
  `crime_num_id` int(11) NOT NULL,
  `rejection_reason` varchar(225) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_request_evidence_court_id_af58d98a` (`court_id`),
  KEY `forensic_request_evidence_crime_num_id_d2681ab6` (`crime_num_id`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_request_evidence` */

insert  into `forensic_request_evidence`(`id`,`status`,`court_id`,`crime_num_id`,`rejection_reason`) values 
(1,'Rejected',1,2,'hhh');

/*Table structure for table `forensic_teeth` */

DROP TABLE IF EXISTS `forensic_teeth`;

CREATE TABLE `forensic_teeth` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `root_diver` varchar(225) NOT NULL,
  `appear` varchar(225) NOT NULL,
  `color` varchar(225) NOT NULL,
  `edge` varchar(225) NOT NULL,
  `teeth_ident` varchar(225) NOT NULL,
  `temp_typ_teeth` varchar(225) NOT NULL,
  `per_typ_teeth` varchar(225) NOT NULL,
  `date_time` varchar(225) NOT NULL,
  `t_status` varchar(225) NOT NULL,
  `crime_num_id` int(11) NOT NULL,
  `fs_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_teeth_crime_num_id_078d97c2` (`crime_num_id`),
  KEY `forensic_teeth_fs_id_69dfd910` (`fs_id`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_teeth` */

insert  into `forensic_teeth`(`id`,`root_diver`,`appear`,`color`,`edge`,`teeth_ident`,`temp_typ_teeth`,`per_typ_teeth`,`date_time`,`t_status`,`crime_num_id`,`fs_id`) values 
(1,'no','SMALL LIGHT & NARROW','MILKY WHITE','SMOOTH CUTTING ','PERMANET','MEDIAL INCISORS','MEDIAL INCISORS','2025-01-16','verified',2,1);

/*Table structure for table `forensic_video_audio` */

DROP TABLE IF EXISTS `forensic_video_audio`;

CREATE TABLE `forensic_video_audio` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `audio` varchar(5000) NOT NULL,
  `video` varchar(5000) NOT NULL,
  `date_time` varchar(225) NOT NULL,
  `va_status` varchar(225) NOT NULL,
  `crime_num_id` int(11) NOT NULL,
  `fs_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_video_audio_crime_num_id_01b6cdfe` (`crime_num_id`),
  KEY `forensic_video_audio_fs_id_8f33f157` (`fs_id`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_video_audio` */

insert  into `forensic_video_audio`(`id`,`audio`,`video`,`date_time`,`va_status`,`crime_num_id`,`fs_id`) values 
(1,'555.mp4','555_jYtuyUx.mp4','2025-01-16','pending',3,3);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
