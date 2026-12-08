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
) ENGINE=MyISAM AUTO_INCREMENT=89 DEFAULT CHARSET=latin1;

/*Data for the table `auth_permission` */

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values 
(1,'Can add log entry',1,'add_logentry'),
(2,'Can change log entry',1,'change_logentry'),
(3,'Can delete log entry',1,'delete_logentry'),
(4,'Can view log entry',1,'view_logentry'),
(5,'Can add permission',2,'add_permission'),
(6,'Can change permission',2,'change_permission'),
(7,'Can delete permission',2,'delete_permission'),
(8,'Can view permission',2,'view_permission'),
(9,'Can add group',3,'add_group'),
(10,'Can change group',3,'change_group'),
(11,'Can delete group',3,'delete_group'),
(12,'Can view group',3,'view_group'),
(13,'Can add user',4,'add_user'),
(14,'Can change user',4,'change_user'),
(15,'Can delete user',4,'delete_user'),
(16,'Can view user',4,'view_user'),
(17,'Can add content type',5,'add_contenttype'),
(18,'Can change content type',5,'change_contenttype'),
(19,'Can delete content type',5,'delete_contenttype'),
(20,'Can view content type',5,'view_contenttype'),
(21,'Can add session',6,'add_session'),
(22,'Can change session',6,'change_session'),
(23,'Can delete session',6,'delete_session'),
(24,'Can view session',6,'view_session'),
(25,'Can add chat',7,'add_chat'),
(26,'Can change chat',7,'change_chat'),
(27,'Can delete chat',7,'delete_chat'),
(28,'Can view chat',7,'view_chat'),
(29,'Can add court',8,'add_court'),
(30,'Can change court',8,'change_court'),
(31,'Can delete court',8,'delete_court'),
(32,'Can view court',8,'view_court'),
(33,'Can add crime',9,'add_crime'),
(34,'Can change crime',9,'change_crime'),
(35,'Can delete crime',9,'delete_crime'),
(36,'Can view crime',9,'view_crime'),
(37,'Can add forensic_staff',10,'add_forensic_staff'),
(38,'Can change forensic_staff',10,'change_forensic_staff'),
(39,'Can delete forensic_staff',10,'delete_forensic_staff'),
(40,'Can view forensic_staff',10,'view_forensic_staff'),
(41,'Can add login',11,'add_login'),
(42,'Can change login',11,'change_login'),
(43,'Can delete login',11,'delete_login'),
(44,'Can view login',11,'view_login'),
(45,'Can add video_audio',12,'add_video_audio'),
(46,'Can change video_audio',12,'change_video_audio'),
(47,'Can delete video_audio',12,'delete_video_audio'),
(48,'Can view video_audio',12,'view_video_audio'),
(49,'Can add teeth',13,'add_teeth'),
(50,'Can change teeth',13,'change_teeth'),
(51,'Can delete teeth',13,'delete_teeth'),
(52,'Can view teeth',13,'view_teeth'),
(53,'Can add request_evidence',14,'add_request_evidence'),
(54,'Can change request_evidence',14,'change_request_evidence'),
(55,'Can delete request_evidence',14,'delete_request_evidence'),
(56,'Can view request_evidence',14,'view_request_evidence'),
(57,'Can add post_mortem',15,'add_post_mortem'),
(58,'Can change post_mortem',15,'change_post_mortem'),
(59,'Can delete post_mortem',15,'delete_post_mortem'),
(60,'Can view post_mortem',15,'view_post_mortem'),
(61,'Can add police_station',16,'add_police_station'),
(62,'Can change police_station',16,'change_police_station'),
(63,'Can delete police_station',16,'delete_police_station'),
(64,'Can view police_station',16,'view_police_station'),
(65,'Can add hair_test',17,'add_hair_test'),
(66,'Can change hair_test',17,'change_hair_test'),
(67,'Can delete hair_test',17,'delete_hair_test'),
(68,'Can view hair_test',17,'view_hair_test'),
(69,'Can add footprint',18,'add_footprint'),
(70,'Can change footprint',18,'change_footprint'),
(71,'Can delete footprint',18,'delete_footprint'),
(72,'Can view footprint',18,'view_footprint'),
(73,'Can add fingerprint',19,'add_fingerprint'),
(74,'Can change fingerprint',19,'change_fingerprint'),
(75,'Can delete fingerprint',19,'delete_fingerprint'),
(76,'Can view fingerprint',19,'view_fingerprint'),
(77,'Can add attendance',20,'add_attendance'),
(78,'Can change attendance',20,'change_attendance'),
(79,'Can delete attendance',20,'delete_attendance'),
(80,'Can view attendance',20,'view_attendance'),
(81,'Can add assign_staff',21,'add_assign_staff'),
(82,'Can change assign_staff',21,'change_assign_staff'),
(83,'Can delete assign_staff',21,'delete_assign_staff'),
(84,'Can view assign_staff',21,'view_assign_staff'),
(85,'Can add chats',22,'add_chats'),
(86,'Can change chats',22,'change_chats'),
(87,'Can delete chats',22,'delete_chats'),
(88,'Can view chats',22,'view_chats');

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
) ENGINE=MyISAM AUTO_INCREMENT=23 DEFAULT CHARSET=latin1;

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values 
(1,'admin','logentry'),
(2,'auth','permission'),
(3,'auth','group'),
(4,'auth','user'),
(5,'contenttypes','contenttype'),
(6,'sessions','session'),
(7,'forensic','chat'),
(8,'forensic','court'),
(9,'forensic','crime'),
(10,'forensic','forensic_staff'),
(11,'forensic','login'),
(12,'forensic','video_audio'),
(13,'forensic','teeth'),
(14,'forensic','request_evidence'),
(15,'forensic','post_mortem'),
(16,'forensic','police_station'),
(17,'forensic','hair_test'),
(18,'forensic','footprint'),
(19,'forensic','fingerprint'),
(20,'forensic','attendance'),
(21,'forensic','assign_staff'),
(22,'forensic','chats');

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=20 DEFAULT CHARSET=latin1;

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values 
(1,'contenttypes','0001_initial','2024-12-11 11:20:24.299023'),
(2,'auth','0001_initial','2024-12-11 11:20:24.323956'),
(3,'admin','0001_initial','2024-12-11 11:20:24.329941'),
(4,'admin','0002_logentry_remove_auto_add','2024-12-11 11:20:24.336921'),
(5,'admin','0003_logentry_add_action_flag_choices','2024-12-11 11:20:24.341908'),
(6,'contenttypes','0002_remove_content_type_name','2024-12-11 11:20:24.349887'),
(7,'auth','0002_alter_permission_name_max_length','2024-12-11 11:20:24.354873'),
(8,'auth','0003_alter_user_email_max_length','2024-12-11 11:20:24.360857'),
(9,'auth','0004_alter_user_username_opts','2024-12-11 11:20:24.367839'),
(10,'auth','0005_alter_user_last_login_null','2024-12-11 11:20:24.373823'),
(11,'auth','0006_require_contenttypes_0002','2024-12-11 11:20:24.378809'),
(12,'auth','0007_alter_validators_add_error_messages','2024-12-11 11:20:24.385792'),
(13,'auth','0008_alter_user_username_max_length','2024-12-11 11:20:24.391775'),
(14,'auth','0009_alter_user_last_name_max_length','2024-12-11 11:20:24.398758'),
(15,'auth','0010_alter_group_name_max_length','2024-12-11 11:20:24.404740'),
(16,'auth','0011_update_proxy_permissions','2024-12-11 11:20:24.409727'),
(17,'auth','0012_alter_user_first_name_max_length','2024-12-11 11:20:24.416708'),
(18,'forensic','0001_initial','2024-12-11 11:20:24.422692'),
(19,'sessions','0001_initial','2024-12-11 11:20:24.427678');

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
('iw3lmlfvmcgi9vxw4i4pxkezirxakgmw','MzZlNjk0OTAxMDFmYmQ5MmZjODNmYWM2MGNhYWM0NDJmZmE5Y2UwMzp7ImxvZ2luX2lkIjo1LCJwX2lkIjoxLCJzbiI6ImNpdHkgcG9saWNlIiwiZnNfaWQiOjEsImNfaWQiOjF9','2024-12-18 03:28:46.669217'),
('hs0pkk0f2yttyza5y0tvxe1aas3zzklt','ODhlN2U5NWI5N2YyMjE3ZjM4NjkyZjEzNGQyYTFmMjhmZjdhYWQ3Njp7ImxvZ2luX2lkIjo0LCJmc19pZCI6Mn0=','2024-12-14 05:18:32.441821'),
('1iyyk0gmb2unfr0edxqncynq4vb1uuwx','M2VhNDYxYmJkOWU3ZGMyOTI3ZmQzZTAyODYzYTdhMzFkOWIwMjM4NTp7ImxvZ2luX2lkIjo1LCJmc19pZCI6MiwiY19pZCI6MSwicF9pZCI6MSwic24iOiJjaXR5IHBvbGljZSJ9','2024-12-18 11:22:01.559006'),
('r6rzbtsaw21zk1uvp76j4g67ql7m04py','eyJkcl9pZCI6MSwibG9naW5faWQiOjJ9:1tLbLw:a0OqMDRcSDMgtc3gzLcZO962J2f8AcMMD-eulIIegJ4','2024-12-26 05:03:08.155501'),
('kqw1hntaliexvl6drxasr6m2ndisb3vp','eyJkcl9pZCI6MSwibG9naW5faWQiOjJ9:1tLbTj:uJHcB7fws0tuH8ouVmmPoSO4WjsPfiT7zYMwwfNv9TQ','2024-12-26 05:11:11.191932'),
('2ygvomg811wwlzfeesg2f6y2ie3k2768','eyJkcl9pZCI6MSwibG9naW5faWQiOjJ9:1tLbVS:047_Ws_1Igb9oSNuI3fOx280rYeSnApztnnGRlliHww','2024-12-26 05:12:58.159833'),
('ckkr3z8w0kzje14j8js1266m3ce3drcb','eyJkcl9pZCI6MSwibG9naW5faWQiOjJ9:1tLboJ:BsWuSFaPqdjWhDcz7nQDXLgkL8EEwgyekqvnj-WeKlk','2024-12-26 05:32:27.628346'),
('6b9k73q12tjqm0vdqog1gciymxnp2ls6','eyJkcl9pZCI6MSwibG9naW5faWQiOjJ9:1tLhpD:w0DnWg6i7mFS3tfC8Cyc_QHyPmKu_aiHfuRG2ZDsMCY','2024-12-26 11:57:47.301943');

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
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_assign_staff` */

insert  into `forensic_assign_staff`(`id`,`status`,`crime_num_id`,`fs_id`) values 
(1,'COLLECTION COMPLETED',1,1),
(3,'ASSIGN STAFF FOR EXAMINATION',1,2);

/*Table structure for table `forensic_attendance` */

DROP TABLE IF EXISTS `forensic_attendance`;

CREATE TABLE `forensic_attendance` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `status` varchar(225) NOT NULL,
  `date` varchar(225) NOT NULL,
  `fs_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_attendance_fs_id_4e6e6b56` (`fs_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_attendance` */

insert  into `forensic_attendance`(`id`,`status`,`date`,`fs_id`) values 
(1,'Present','2024-11-29',1),
(2,'Present','2024-11-30',2),
(3,'Present','2024-12-05',1);

/*Table structure for table `forensic_chats` */

DROP TABLE IF EXISTS `forensic_chats`;

CREATE TABLE `forensic_chats` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `from_id` bigint(20) NOT NULL,
  `to_id` bigint(20) NOT NULL,
  `message` varchar(225) NOT NULL,
  `date_time` varchar(225) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_chats` */

insert  into `forensic_chats`(`id`,`from_id`,`to_id`,`message`,`date_time`) values 
(1,2,1,'gttt','2024-12-12 11:02:27.627349'),
(2,1,2,'hii','2024-12-12 11:03:38.914683');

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
(1,'4578','EKMCOURT','MUNSIF COURT','KERALA','EKM','ekmcourt 12/4674','678921','9977555589','8899006611','sathyavan murthy',5);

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
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_crime` */

insert  into `forensic_crime`(`id`,`fname`,`lname`,`designation`,`case_num`,`type_of_crime`,`latitude`,`longitude`,`status`,`date`,`station_num_id`) values 
(1,'kriss','k','CIRCLE','34690','MURDER','9.98319264911614','76.3000478255005','COLLECTION COMPLETED','2024-11-28',1);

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
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_fingerprint` */

insert  into `forensic_fingerprint`(`id`,`pattern`,`ref_point`,`met_of_coll`,`add_info`,`image`,`date_time`,`f_status`,`crime_num_id`,`fs_id`) values 
(1,'ARCH','BIFURCATION','GREY POWDER','			nill','Typical-fingerprint-as-scanned-by-optical-fingerprint-scanner.png','2024-11-29','verified',1,1);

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
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_footprint` */

insert  into `forensic_footprint`(`id`,`left_len`,`left_width`,`right_len`,`right_width`,`add_info`,`height`,`gender`,`date_time`,`ft_status`,`crime_num_id`,`fs_id`) values 
(1,'6','7','4','5','nil','42','Male','2024-11-29','verified',1,1);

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
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_forensic_staff` */

insert  into `forensic_forensic_staff`(`id`,`fname`,`lname`,`gender`,`dob`,`state`,`district`,`city`,`address`,`pincode`,`phone`,`alt_phone`,`email`,`doj`,`photo`,`login_id`) values 
(1,'Soniya','Akku','FEMALE','1998-05-16','KERALA','THRISSUR','chalakudy','akkuvilla kurivila nagar castle road p.o','635701','9922776689','7799112233','akku98@gmail.com','2024-06-01','gym1.jpg',3),
(2,'vismaya','k','FEMALE','2024-11-30','KERALA','ALAPPUZHA','vadanam','vismayabhavann 23/45 arakunnam p o ','635701','7788990066','8899114455','vis@gmail.com','2019-07-02','top-view-image-motivated-employees-working-together-office-official-meeting-concept-business.jpg',4);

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
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_hair_test` */

insert  into `forensic_hair_test`(`id`,`hair_fiber`,`dia_medu`,`dia_hair`,`which_part`,`pre_barr_bodies`,`animal_or_human`,`gender`,`date_time`,`ht_status`,`crime_num_id`,`fs_id`) values 
(1,'Hair','2','1','HAIR ON SCALP','on','animal hair','MALE','2024-11-29','verified',1,1);

/*Table structure for table `forensic_login` */

DROP TABLE IF EXISTS `forensic_login`;

CREATE TABLE `forensic_login` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `usernames` varchar(225) NOT NULL,
  `password` varchar(225) NOT NULL,
  `usertype` varchar(225) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=6 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_login` */

insert  into `forensic_login`(`id`,`usernames`,`password`,`usertype`) values 
(1,'admin','admin','admin'),
(2,'pol','pol','POLICE'),
(3,'55328','1998-05-16','FORENSIC STAFF'),
(4,'507418','2024-11-30','FORENSIC STAFF'),
(5,'co','co','COURT');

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
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_police_station` */

insert  into `forensic_police_station`(`id`,`st_reg_num`,`zone`,`district`,`city`,`pincode`,`station_name`,`address`,`email`,`phone`,`alt_phone`,`login_id`) values 
(1,'st4567','SOUTH ZONE','ALAPPUZHA','vadanam','678096','city police','citypolice ','citypolicestation@gmail.com','9977554433','8899664400',2);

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
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_post_mortem` */

insert  into `forensic_post_mortem`(`id`,`body_temp`,`changes_in_eye`,`livor_mortis`,`degradation`,`time_snc_death_in_hrs`,`degradation_time`,`date_time`,`pm_status`,`crime_num_id`,`fs_id`) values 
(1,'32','0','LATER STAGE','Epidermis get denuded ','1HR to HOURS SINCE DEATH HAPPEN','24-48 HOURS SINCE DEATH HAPPEN','2024-11-29','verified',1,1);

/*Table structure for table `forensic_request_evidence` */

DROP TABLE IF EXISTS `forensic_request_evidence`;

CREATE TABLE `forensic_request_evidence` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `status` varchar(225) NOT NULL,
  `court_id` bigint(20) NOT NULL,
  `crime_num_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `forensic_request_evidence_court_id_af58d98a` (`court_id`),
  KEY `forensic_request_evidence_crime_num_id_d2681ab6` (`crime_num_id`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `forensic_request_evidence` */

insert  into `forensic_request_evidence`(`id`,`status`,`court_id`,`crime_num_id`) values 
(1,'Accepted',1,1);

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
(1,'yes','SMALL LIGHT & NARROW','MILKY WHITE','SMOOTH CUTTING ','TEMPORARY','CANINES','FIRST MOLAR','2024-11-29','verified',1,1);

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
(1,'WhatsApp Ptt 2024-11-29 at 5.08.03 PM.ogg','WhatsApp Video 2024-11-29 at 5.05.42 PM.mp4','2024-11-29','pending',1,1);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
