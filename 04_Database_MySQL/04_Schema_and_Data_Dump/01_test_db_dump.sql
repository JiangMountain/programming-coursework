/*
 Navicat Premium Data Transfer

 Source Server         : 本地数据库
 Source Server Type    : MySQL
 Source Server Version : 80043
 Source Host           : localhost:3306
 Source Schema         : test

 Target Server Type    : MySQL
 Target Server Version : 80043
 File Encoding         : 65001

 Date: 11/11/2026 11:44:13
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for tb_class
-- ----------------------------
DROP TABLE IF EXISTS `tb_class`;
CREATE TABLE `tb_class`  (
  `class_id` char(5) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '班级号',
  `class_name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '班级名称',
  `department_id` char(3) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '部门号',
  PRIMARY KEY (`class_id`) USING BTREE,
  UNIQUE INDEX `class_name`(`class_name`) USING BTREE,
  INDEX `fk_cl_de`(`department_id`) USING BTREE,
  CONSTRAINT `fk_cl_de` FOREIGN KEY (`department_id`) REFERENCES `tb_department` (`department_id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tb_class
-- ----------------------------
INSERT INTO `tb_class` VALUES ('B1001', '22计科1班', 'X01');
INSERT INTO `tb_class` VALUES ('B1002', '22计科2班', 'X01');
INSERT INTO `tb_class` VALUES ('B1003', '22计科3班', 'X01');
INSERT INTO `tb_class` VALUES ('B1004', '22计科4班', 'X01');
INSERT INTO `tb_class` VALUES ('B1005', '22计科5班（Z）', 'X01');
INSERT INTO `tb_class` VALUES ('B1006', '22计科6班（Z）', 'X01');
INSERT INTO `tb_class` VALUES ('B1007', '22软件1班', 'X01');
INSERT INTO `tb_class` VALUES ('B1008', '22软件2班', 'X01');
INSERT INTO `tb_class` VALUES ('B1009', '22软件3班', 'X01');
INSERT INTO `tb_class` VALUES ('B1010', '22软件4班', 'X01');
INSERT INTO `tb_class` VALUES ('B1011', '22软件5班', 'X01');
INSERT INTO `tb_class` VALUES ('B1012', '22软件6班（Z）', 'X01');
INSERT INTO `tb_class` VALUES ('B1013', '22软件7班（Z）', 'X01');
INSERT INTO `tb_class` VALUES ('B1014', '22网工1班', 'X01');
INSERT INTO `tb_class` VALUES ('B1015', '22网工2班', 'X01');
INSERT INTO `tb_class` VALUES ('B2001', '22机制1班', 'X02');
INSERT INTO `tb_class` VALUES ('B2002', '22机制2班', 'X02');
INSERT INTO `tb_class` VALUES ('B2003', '22机制3班', 'X02');
INSERT INTO `tb_class` VALUES ('B2004', '22机器人1班', 'X02');
INSERT INTO `tb_class` VALUES ('B2005', '22机器人2班', 'X02');
INSERT INTO `tb_class` VALUES ('B2006', '22机器人3班', 'X02');
INSERT INTO `tb_class` VALUES ('B2007', '22工设1班', 'X02');
INSERT INTO `tb_class` VALUES ('B2008', '22工设2班', 'X02');
INSERT INTO `tb_class` VALUES ('B2009', '22工设3班', 'X02');
INSERT INTO `tb_class` VALUES ('B3001', '22造价1班', 'X02');
INSERT INTO `tb_class` VALUES ('B3002', '22造价2班', 'X03');
INSERT INTO `tb_class` VALUES ('B3003', '22造价3班', 'X03');
INSERT INTO `tb_class` VALUES ('B4001', '22人资1班', 'X04');
INSERT INTO `tb_class` VALUES ('B4002', '22人资2班', 'X04');
INSERT INTO `tb_class` VALUES ('B4003', '22人资3班', 'X04');
INSERT INTO `tb_class` VALUES ('B4004', '22物流1班', 'X04');
INSERT INTO `tb_class` VALUES ('B4005', '22物流2班', 'X04');
INSERT INTO `tb_class` VALUES ('B4006', '22物流3班', 'X04');
INSERT INTO `tb_class` VALUES ('B4007', '22营销1班', 'X04');
INSERT INTO `tb_class` VALUES ('B4008', '22营销2班', 'X04');
INSERT INTO `tb_class` VALUES ('B4009', '22营销3班', 'X04');
INSERT INTO `tb_class` VALUES ('B5001', '22财务管理1班', 'X05');
INSERT INTO `tb_class` VALUES ('B5002', '22财务管理2班', 'X05');
INSERT INTO `tb_class` VALUES ('B5003', '22财务管理3班', 'X05');
INSERT INTO `tb_class` VALUES ('B5004', '22会计1班', 'X05');
INSERT INTO `tb_class` VALUES ('B5005', '22会计2班', 'X05');
INSERT INTO `tb_class` VALUES ('B5006', '22会计3班', 'X05');
INSERT INTO `tb_class` VALUES ('B5007', '22经济1班', 'X05');
INSERT INTO `tb_class` VALUES ('B5008', '22经济2班', 'X05');
INSERT INTO `tb_class` VALUES ('B8001', '22人文1班', 'X08');

-- ----------------------------
-- Table structure for tb_course
-- ----------------------------
DROP TABLE IF EXISTS `tb_course`;
CREATE TABLE `tb_course`  (
  `course_id` char(5) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '课程号',
  `course_name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '课程名称',
  `course_type` enum('公共必修课','公共选修课','专业基础课','专业选修课','集中实践课','拓展课') CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '课程类型',
  `course_credit` tinyint(0) UNSIGNED NULL DEFAULT NULL COMMENT '课程学分',
  `course_describe` text CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL COMMENT '课程描述',
  PRIMARY KEY (`course_id`) USING BTREE,
  UNIQUE INDEX `course_name`(`course_name`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tb_course
-- ----------------------------
INSERT INTO `tb_course` VALUES ('K1001', '数据库原理与应用', '专业基础课', 4, '数据库原理与应用是本科计算机类专业的专业必修课，是一门理论与实践结合非常紧密的课程，是JAVA、Python、WEB开发技术等课程必不可少的一门前期必修课，该课程在计算机类专业的课程体系中起着承上启下的作用。本课程讲解数据库系统开发过程中所需的数据库、工作表、视图、索引、触发器以及对数据进行增删改操作，保障数据的安全性、统一性等知识点，以“综合性、实战型”的实践项目为教学目标，引入通关式的教学模式，教学内容和实践项目从易到难，一关一关地往下走，环环相扣，不断挑战和满足学生的学习成就感。在学期初设定一个一般难度的系统作为学习效果目标，在教学大纲中拆分课程知识点对应目标系统的子功能，在每一次教学活动中创设一个真实情境（目标系统的子功能）来不断激发学生的学习热情，让学生知道“我这节课认真听了，我就能做出系统的这个效果，我就能拿我做的项目参加学科竞赛和申报项目”，从而让学习变成有激励，有目标，有动力的主动学习。');
INSERT INTO `tb_course` VALUES ('K1002', '面向对象程序设计', '专业基础课', 3, '面向对象程序设计方法是尽可能模拟人类的思维方式，使得软件的开发方法与过程尽可能接近人类认识世界、解决现实问题的方法和过程，它是对计算机的结构化方法的深入、发展和补充，达到了软件工程的三个主要目标，即重用性、灵活性和扩展性，因此对程序设计感兴趣的同学，有必要学习掌握面向对象程序设计的方法与技术。');
INSERT INTO `tb_course` VALUES ('K1003', '大学英语', '公共必修课', 3, '《大学英语》是大学里的一门必修的公共基础课，为两学年的课程。本课程包括听、说、读、写、译等各方面的教学内容，属于基础阶段教学。');
INSERT INTO `tb_course` VALUES ('K1004', '信息安全管理', '专业选修课', 4, '《信息安全管理》课程是信息管理与信息系统专业高等教育的专业核心课程。《信息安全管理》以信息安 全为逻辑起点，以掌握一定信息管理及信息技术理论知识的学生为讲授对象，是集理论性与应用性为一体的学科。 通过本课程的学习，使学生掌握信息安全管理相关的内容、方法、原理及基础理论，并能了解结合实际如何运用这些 基本原理、方法，保障各实体的信息安全。');
INSERT INTO `tb_course` VALUES ('K1005', '网页设计', '专业选修课', 3, ' 本课程以学生能独立完成静态网站开发和维护的实际工作能力为学习目标， 要求学生掌握HTML语言的文档结构和基本标签使用。能综合应用Dreamweaver 软件、HTML和CSS技术制作网页，掌握规划、开发、发布和管理静态网站的专 业知识和技能。');
INSERT INTO `tb_course` VALUES ('K1006', '数据库原理与应用课程设计', '集中实践课', 1, '学生通过本课程的学习具备开发一个给定功能的一般复杂程度的系统，如：教学管理系统、人事管理系统、社区人员管理系统等，同时具备在开发过程中找出错误和漏洞，并解决错误和漏洞的能力。');
INSERT INTO `tb_course` VALUES ('K1007', '工作室教学', '拓展课', 3, '工作室教学模式是集教学、研究、生产、实践于一体，注重学生专业应用能力的培养，将课程、教室 与生产实践融为一体，以课题研究及承接技术项目为主要任务，将生产与教学、理论与实践紧密结合的一种 教学模式。在教学内容上，注重知识的应用性；在教学形式上，以研究型教学为主；在教学方式上，以项目式、 开放式、互动式教学为主；在教学成果上，以论文、研究报告、作品为主。 ');
INSERT INTO `tb_course` VALUES ('K2001', '体育', '公共必修课', 2, '体育课程是学生以身体练习为主要手段，通过合理的体育教育和科学的体育锻炼过程，达到增强体质、增进健康和提高体育素养为主要目标的公共必修课程；是学校课程体系的重要组成部分；是学校体育工作的中心环节。是我国实现素质教育和促进学生适应社会、培养学生完整个性的有效途径。');
INSERT INTO `tb_course` VALUES ('K2002', '创新创业', '公共选修课', 4, '《创新创业》课程是面向全校学生开展创新创业教育的核心课程。通过创新创业教育教学，促使学生树立创新、创业意识，提升创业精神，掌握创业的基础知识和基本理论，熟悉创业的基本流程和基本方法，了解创业的法律法规和相关政策，激发学生的创业意识，提高学生的社会责任感、创新创业精神、创新创业意识和创新创业能力，促进学生创业就业和全面发展。把创业教育融入人才培养体系，贯穿人才培养全过程，面向全体学生广泛、系统开展，让学生不断增强自身就业竞争能力和社会适应能力，成为适应创新型国家建设需要的高水平创新人才。');
INSERT INTO `tb_course` VALUES ('K2003', '数字电子技术', '专业基础课', 4, '数字电子技术课程是电气类、电子信息类、计算机类、自动化类及生医类等专业学生的技术基础课，也是高校相关专业研究生考试的必考课程、从事电子技术相关的工程技术人员和广大电子爱好者的参考课程。\r\n数字电子技术课程是电气类、电子信息类、计算机类、自动化类及生医类等专业学生的技术基础课，也是高校相关专业研究生考试的必考课程、从事电子技术相关的工程技术人员和广大电子爱好者的参考课程。\r\n数字电子技术课程是电气类、电子信息类、计算机类、自动化类及生医类等专业学生的技术基础课，也是高校相关专业研究生考试的必考课程、从事电子技术相关的工程技术人员和广大电子爱好者的参考课程。');
INSERT INTO `tb_course` VALUES ('K2004', '数字信息处理', '专业基础课', 4, '《数字信号处理》这门课介绍的是：将事物的运动变化转变为一串数字，并用计算的方法从中提取有用的信息，以满足我们实际应用的需求。\r\n《数字信号处理》这门课介绍的是：将事物的运动变化转变为一串数字，并用计算的方法从中提取有用的信息，以满足我们实际应用的需求。');
INSERT INTO `tb_course` VALUES ('K2005', '高频电子线路', '公共选修课', 3, '高频电子线路课程包括高频电路基础、高频小信号放大器、高频功率放大器、正弦波振荡器、振幅调制与解调及混频电路、角度调制与解调电路等内容。');
INSERT INTO `tb_course` VALUES ('K2006', '电子技术综合设计', '集中实践课', 1, '《电子技术综合设计》是大电子类各专业在第7 学期开设的一门专业必修实践课程,属于工程 实践类课程,内容综合了在大电子类专业的多 门理论课知识,融入工程设计理念,在实践教 学中有着重要地位。');
INSERT INTO `tb_course` VALUES ('K2007', '考研类课程', '拓展课', 3, '考研考四门课程,包括两门公共课、一门基础课(数学或专业基础)、一门专业课。两门公共课分别是政治、英语;一门基础课是数学或专业基础;一门专业课就是依据我们报考的专业所出具的专业课考试,主要分为13大类:哲学、经济学、法学、教育学、文学、历史学、理学、工学、农学、医学、军事学、管理学、艺术学等。');
INSERT INTO `tb_course` VALUES ('K3001', '大学计算机基础', '公共必修课', 3, '计算机基础知识 主要知识点包括计算机的工作原理、计算机的发展简史、计算机系统的硬件结构及软件结构、数据在计算机中的表示、微型计算机的硬件配置与软件配置、计算科学的学科分类和未来发展方向。');
INSERT INTO `tb_course` VALUES ('K3002', '创新创业竞赛', '公共选修课', 3, '《创新创业竞赛》课程是面向全校学生开展创新创业教育的核心课程。通过创新创业教育教学，促使学生树立创新、创业意识，提升创业精神，掌握创业的基础知识和基本理论，熟悉创业的基本流程和基本方法，了解创业的法律法规和相关政策，激发学生的创业意识，提高学生的社会责任感、创新创业精神、创新创业意识和创新创业能力，促进学生创业就业和全面发展。把创业教育融入人才培养体系，贯穿人才培养全过程，面向全体学生广泛、系统开展，让学生不断增强自身就业竞争能力和社会适应能力，成为适应创新型国家建设需要的高水平创新人才。');
INSERT INTO `tb_course` VALUES ('K3003', '工程力学', '专业基础课', 4, '该课程共包括课程概论、静力学基础、平面力系、摩擦、空间力系和重心、拉伸和压缩、扭转、弯曲、应力状态分析和强度理论、组合变形、压杆的稳定性这十一讲内容。');
INSERT INTO `tb_course` VALUES ('K3004', '建筑结构', '专业基础课', 4, '建筑结构是建设工程管理学科的基础课程，指在建筑物中，由建筑材料做成用来承受各种荷载或者作用，以起到骨架作用的空间受力体系。');
INSERT INTO `tb_course` VALUES ('K3005', '建设项目评估', '专业选修课', 2, '《建设程项目评估》是“工程管理”和“工程造价”专业一门重要的专业必修课程,是一门方法和技能型课程,建设项目投资机会研究、可行性研究、项目评估及项目后评估是“工程管理”和“工程造价”专业从事项目前开发论证评估和项目后管理工作所要求具备的基本工作技能。');
INSERT INTO `tb_course` VALUES ('K4001', '汤致远', '专业选修课', 3, 'The reason why a great man is great is that he resolves to be a great man. The past has no power over the present moment. Navicat Monitor requires a repository to store alerts and metrics for historical analysis. Navicat Data Modeler is a powerful and cost-effective database design tool which helps you build high-quality conceptual, logical and physical data models. Navicat Data Modeler enables you to build high-quality conceptual, logical and physical data models for a wide variety of audiences. Navicat 15 has added support for the system-wide dark mode. A man’s best friends are his ten fingers. To start working with your server in Navicat, you should first establish a connection or several connections using the Connection window. After comparing data, the window shows the number of records that will be inserted, updated or deleted in the target. A comfort zone is a beautiful place, but nothing ever grows there. Navicat Cloud could not connect and access your databases. By which it means, it could only store your connection settings, queries, model files, and virtual group; your database passwords and data (e.g. tables, views, etc) will not be stored to Navicat Cloud. Navicat Data Modeler enables you to build high-quality conceptual, logical and physical data models for a wide variety of audiences. It can also manage cloud databases such as Amazon Redshift, Amazon RDS, Alibaba Cloud. Features in Navicat are sophisticated enough to provide professional developers for all their specific needs, yet easy to learn for users who are new to database server. Instead of wondering when your next vacation is, maybe you should set up a life you don’t need to escape from. If your Internet Service Provider (ISP) does not provide direct access to its server, Secure Tunneling Protocol (SSH) / HTTP is another solution. In other words, Navicat provides the ability for data in different databases and/or schemas to be kept up-to-date so that each repository contains the same information. Remember that failure is an event, not a person. Navicat 15 has added support for the system-wide dark mode. The past has no power over the present moment. It provides strong authentication and secure encrypted communications between two hosts, known as SSH Port Forwarding (Tunneling), over an insecure network. The Main Window consists of several toolbars and panes for you to work on connections, database objects and advanced tools. It wasn’t raining when Noah built the ark. A man is not old until regrets take the place of dreams. In the Objects tab, you can use the List List, Detail Detail and ER Diagram ER Diagram buttons to change the object view. Such sessions are also susceptible to session hijacking, where a malicious user takes over your session once you have authenticated. The reason why a great man is great is that he resolves to be a great man. The On Startup feature allows you to control what tabs appear when you launch Navicat. It provides strong authentication and secure encrypted communications between two hosts, known as SSH Port Forwarding (Tunneling), over an insecure network. Navicat allows you to transfer data from one database and/or schema to another with detailed analytical process. Navicat Monitor is a safe, simple and agentless remote server monitoring tool that is packed with powerful features to make your monitoring effective as possible. The reason why a great man is great is that he resolves to be a great man. Navicat provides powerful tools for working with queries: Query Editor for editing the query text directly, and Query Builder, Find Builder or Aggregate Builder for building queries visually. The Main Window consists of several toolbars and panes for you to work on connections, database objects and advanced tools. In a Telnet session, all communications, including username and password, are transmitted in plain-text, allowing anyone to listen-in on your session and steal passwords and other information. The On Startup feature allows you to control what tabs appear when you launch Navicat. To clear or reload various internal caches, flush tables, or acquire locks, control-click your connection in the Navigation pane and select Flush and choose the flush option. You must have the reload privilege to use this feature. Genius is an infinite capacity for taking pains. If it scares you, it might be a good thing to try. It wasn’t raining when Noah built the ark. Secure SHell (SSH) is a program to log in into another computer over a network, execute commands on a remote server, and move files from one machine to another. Navicat authorizes you to make connection to remote servers running on different platforms (i.e. Windows, macOS, Linux and UNIX), and supports PAM and GSSAPI authentication. Navicat provides a wide range advanced features, such as compelling code editing capabilities, smart code-completion, SQL formatting, and more. Optimism is the one quality more associated with success and happiness than any other. Secure SHell (SSH) is a program to log in into another computer over a network, execute commands on a remote server, and move files from one machine to another. I may not have gone where I intended to go, but I think I have ended up where I needed to be. A query is used to extract data from the database in a readable format according to the user\'s request. Navicat Cloud provides a cloud service for synchronizing connections, queries, model files and virtual group information from Navicat, other Navicat family members, different machines and different platforms. It provides strong authentication and secure encrypted communications between two hosts, known as SSH Port Forwarding (Tunneling), over an insecure network. Export Wizard allows you to export data from tables, collections, views, or query results to any available formats. I may not have gone where I intended to go, but I think I have ended up where I needed to be. Instead of wondering when your next vacation is, maybe you should set up a life you don’t need to escape from. If it scares you, it might be a good thing to try. Navicat Monitor is a safe, simple and agentless remote server monitoring tool that is packed with powerful features to make your monitoring effective as possible. Import Wizard allows you to import data to tables/collections from CSV, TXT, XML, DBF and more. Difficult circumstances serve as a textbook of life for people. A query is used to extract data from the database in a readable format according to the user\'s request. The Main Window consists of several toolbars and panes for you to work on connections, database objects and advanced tools. After logged in the Navicat Cloud feature, the Navigation pane will be divided into Navicat Cloud and My Connections sections. The Navigation pane employs tree structure which allows you to take action upon the database and their objects through their pop-up menus quickly and easily. Secure Sockets Layer(SSL) is a protocol for transmitting private documents via the Internet. The reason why a great man is great is that he resolves to be a great man. All journeys have secret destinations of which the traveler is unaware. The Information Pane shows the detailed object information, project activities, the DDL of database objects, object dependencies, membership of users/roles and preview. To successfully establish a new connection to local/remote server - no matter via SSL, SSH or HTTP, set the database login information in the General tab. Export Wizard allows you to export data from tables, collections, views, or query results to any available formats. To successfully establish a new connection to local/remote server - no matter via SSL, SSH or HTTP, set the database login information in the General tab. In the middle of winter I at last discovered that there was in me an invincible summer. Secure SHell (SSH) is a program to log in into another computer over a network, execute commands on a remote server, and move files from one machine to another. Navicat authorizes you to make connection to remote servers running on different platforms (i.e. Windows, macOS, Linux and UNIX), and supports PAM and GSSAPI authentication. To successfully establish a new connection to local/remote server - no matter via SSL or SSH, set the database login information in the General tab. It is used while your ISPs do not allow direct connections, but allows establishing HTTP connections. A man’s best friends are his ten fingers. You will succeed because most people are lazy. I may not have gone where I intended to go, but I think I have ended up where I needed to be. Navicat Cloud provides a cloud service for synchronizing connections, queries, model files and virtual group information from Navicat, other Navicat family members, different machines and different platforms. All journeys have secret destinations of which the traveler is unaware. Navicat Monitor requires a repository to store alerts and metrics for historical analysis.');
INSERT INTO `tb_course` VALUES ('K4002', '统计学', '公共选修课', 3, '《统计学》是高等学校经济学类、工商管理类本科学生的核心课程之一,是研究数据收集、整理和分析的方法论科学,其目的是探索数据内在的数量规律性,以达到对客观事物的科学认识。');
INSERT INTO `tb_course` VALUES ('K4003', '物流信息管理', '专业基础课', 4, '《物流信息管理》课程讲当计算机出现之后，伴随着信息技术的发展出现了基于信息技术的物流信息系统。物流信息系统是利用计算机技术和通信技术，对物流信息进行收集、整理、加工、存储、服务等工作的人―机系统。');
INSERT INTO `tb_course` VALUES ('K4004', '大数据供应链', '专业选修课', 3, '本课程详细介绍了供应链管理、大数据运营管理理论,详细介绍了数字化供应链的运营模式与信息系统,来阐述供应链构建的原理与方法。同时,本课程结合企业运营现状,融合教学、研究、实践、实务为一体,让企业开始关注与重视供应链数字化管理的经营战略,并从中受益');
INSERT INTO `tb_course` VALUES ('K4005', '企业生产实习', '集中实践课', 1, '生产实习是本专业的重要实践性教学环节，它对于巩固所学理论知识，获得本专业的初步实际知识，培养学生实际工作能力和专业技能，以及提高学生品德素质方面具有重要作用。通过在相关企业的实习，使学生在学习期间能直接了解和学习与本专业有关的生产实际知识，在产品制造工艺流程、模具分析与制造、运行等方面建立感性认识，为专业课学习及毕业设计等教学环节打下良好的实践基础。同时在实习过程中学习工人师傅的吃苦耐劳的精神和精益求精的职业道德，培养学生理论联系实际的作风和调查研究、分析生产实际问题的能力和方法。');
INSERT INTO `tb_course` VALUES ('K4006', '计算机等级考试', '拓展课', 1, '全国计算机等级考试（National Computer Rank Examination，简称NCRE），是经原国家教育委员会（现教育部）批准，由教育部考试中心主办，面向社会，用于考查应试人员计算机应用知识与技能的全国性计算机水平考试体系。');
INSERT INTO `tb_course` VALUES ('K5001', '国家安全教育', '公共必修课', 3, '本课程主要内容包括总体国家安全观、政治安全、国土安全、军事安全、经济安全、文化安全、社会安全、科技安全、网络安全、生态安全、资源安全、核安全、海外利益安全、新型领域安全等内容;公共安全教育主要包括人身安全、公共卫生安全、财产安全、心理安全、消防安全、应急处置、预防违法犯罪、防范邪教等内容。');
INSERT INTO `tb_course` VALUES ('K5002', '劳动教育', '公共选修课', 2, '围绕劳动主题,从历史到未来,完整勾勒出劳动科学的基本样貌,包括劳动的思想、劳动与人生、劳动与经济、劳动与法律、劳动与安全、劳动的未来等内容,强化马克思主义劳动观教育,使学生掌握与自身未来职业发展密切相关的通用劳动科学知识。');
INSERT INTO `tb_course` VALUES ('K5003', '财务管理', '专业基础课', 4, '财务管理学是研究如何通过计划、决策、控制、考核、监督等管理活动对资金运动进行管理，以提高资金效益的一门经营管理学科。它是以经济学原理和经济管理理论为指导，结合组织生产力和处理生产关系的有关问题，对企业和国民经济各部门财务管理工作进行科学总结而形成的知识体系。');
INSERT INTO `tb_course` VALUES ('K5004', '审计学', '专业选修课', 3, '审计学》是会计学专业的专业核心课程,课程以注册会计师审计为主线,系统、全面地介绍了注册会计师审计的性质、基本原理、测试流程、业务循环审计及出具审计报告,使学生熟练掌握审计工作的基本理论、基本知识和基本技能,与会计师事务所行业、企业、职业“三对接”培养高层次应用型人才。');
INSERT INTO `tb_course` VALUES ('K5005', '公司治理', '拓展课', 2, '本课程通过介绍公司治理的由来与概念、治理主体与客体、基本理论、股东大会、董事会、监事会、高管、全球代表性的三大治理模式、中国国有企业的治理机制及上市公司的治理实践等知识,让学生对公司治理理论、治理模式的运行机理、中外治理实践的比较等有清晰的认知与掌握,并结合典型的公司治理案例及全球公司治理改革的实践探索,深入探讨中国企业公司治理改革面临的约束条件与发展趋势。');

-- ----------------------------
-- Table structure for tb_department
-- ----------------------------
DROP TABLE IF EXISTS `tb_department`;
CREATE TABLE `tb_department`  (
  `department_id` char(3) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '部门号',
  `department_name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '部门名称',
  `department_phone` varchar(11) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '部门联系方式',
  `department_address` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '部门所在地址',
  PRIMARY KEY (`department_id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tb_department
-- ----------------------------
INSERT INTO `tb_department` VALUES ('X01', '计算机学院', '87471231', '信息楼');
INSERT INTO `tb_department` VALUES ('X02', '智能制造与电气工程学院', '87471232', '9栋教学楼');
INSERT INTO `tb_department` VALUES ('X03', '建筑工程学院', '87471233', '8栋教学楼');
INSERT INTO `tb_department` VALUES ('X04', '工商管理学院', '87471234', '7栋教学楼3楼');
INSERT INTO `tb_department` VALUES ('X05', '经济管理学院', '87471235', '7栋教学楼6楼');
INSERT INTO `tb_department` VALUES ('X06', '外国语学院', '87471235', '6栋教学楼4楼');
INSERT INTO `tb_department` VALUES ('X07', '艺术设计学院', '87471236', '6栋教学楼5楼');
INSERT INTO `tb_department` VALUES ('X08', '人文与教育学院', '87471236', '行政楼');

-- ----------------------------
-- Table structure for tb_grade
-- ----------------------------
DROP TABLE IF EXISTS `tb_grade`;
CREATE TABLE `tb_grade`  (
  `student_id` bigint(0) NOT NULL,
  `course_id` char(5) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL,
  `grade_score` tinyint(0) UNSIGNED NULL DEFAULT NULL,
  `grade_level` enum('优秀','良好','中等','及格','不及格') CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL,
  INDEX `fk_gr_co`(`course_id`) USING BTREE,
  INDEX `fk_gr_st`(`student_id`) USING BTREE,
  CONSTRAINT `fk_gr_co` FOREIGN KEY (`course_id`) REFERENCES `tb_course` (`course_id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `fk_gr_st` FOREIGN KEY (`student_id`) REFERENCES `tb_student` (`student_id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tb_grade
-- ----------------------------
INSERT INTO `tb_grade` VALUES (20220101156, 'K2002', 49, NULL);
INSERT INTO `tb_grade` VALUES (20220101003, 'K1001', 69, NULL);
INSERT INTO `tb_grade` VALUES (20220101156, 'K5004', 44, NULL);
INSERT INTO `tb_grade` VALUES (20220101089, 'K5004', 55, NULL);
INSERT INTO `tb_grade` VALUES (20220101133, 'K5003', 66, NULL);
INSERT INTO `tb_grade` VALUES (20220101175, 'K4002', 65, NULL);
INSERT INTO `tb_grade` VALUES (20220101153, 'K4002', 49, NULL);
INSERT INTO `tb_grade` VALUES (20220101142, 'K4006', 80, NULL);
INSERT INTO `tb_grade` VALUES (20220101147, 'K2004', 43, NULL);
INSERT INTO `tb_grade` VALUES (20220101129, 'K1006', 69, NULL);
INSERT INTO `tb_grade` VALUES (20220101127, 'K1005', 42, NULL);
INSERT INTO `tb_grade` VALUES (20220101195, 'K1004', 67, NULL);
INSERT INTO `tb_grade` VALUES (20220101115, 'K2006', 66, NULL);
INSERT INTO `tb_grade` VALUES (20220101171, 'K5001', 66, NULL);
INSERT INTO `tb_grade` VALUES (20220101053, 'K2006', 78, NULL);
INSERT INTO `tb_grade` VALUES (20220101073, 'K2005', 52, NULL);
INSERT INTO `tb_grade` VALUES (20220101109, 'K5003', 95, NULL);
INSERT INTO `tb_grade` VALUES (20220101007, 'K2001', 63, NULL);
INSERT INTO `tb_grade` VALUES (20220101194, 'K2007', 84, NULL);
INSERT INTO `tb_grade` VALUES (20220101136, 'K1003', 92, NULL);
INSERT INTO `tb_grade` VALUES (20220101065, 'K4003', 87, NULL);
INSERT INTO `tb_grade` VALUES (20220101032, 'K4002', 93, NULL);
INSERT INTO `tb_grade` VALUES (20220101104, 'K2007', 63, NULL);
INSERT INTO `tb_grade` VALUES (20220101062, 'K1004', 60, NULL);
INSERT INTO `tb_grade` VALUES (20220101117, 'K5004', 95, NULL);
INSERT INTO `tb_grade` VALUES (20220101094, 'K1006', 55, NULL);
INSERT INTO `tb_grade` VALUES (20220101064, 'K4004', 91, NULL);
INSERT INTO `tb_grade` VALUES (20220101078, 'K1006', 75, NULL);
INSERT INTO `tb_grade` VALUES (20220101018, 'K2006', 71, NULL);
INSERT INTO `tb_grade` VALUES (20220101021, 'K5002', 47, NULL);
INSERT INTO `tb_grade` VALUES (20220101064, 'K2003', 53, NULL);
INSERT INTO `tb_grade` VALUES (20220101198, 'K4005', 49, NULL);
INSERT INTO `tb_grade` VALUES (20220101046, 'K4001', 47, NULL);
INSERT INTO `tb_grade` VALUES (20220101042, 'K4006', 97, NULL);
INSERT INTO `tb_grade` VALUES (20220101196, 'K4006', 76, NULL);
INSERT INTO `tb_grade` VALUES (20220101150, 'K2005', 40, NULL);
INSERT INTO `tb_grade` VALUES (20220101013, 'K3003', 82, NULL);
INSERT INTO `tb_grade` VALUES (20220101020, 'K5003', 50, NULL);
INSERT INTO `tb_grade` VALUES (20220101099, 'K5003', 44, NULL);
INSERT INTO `tb_grade` VALUES (20220101030, 'K1001', 48, NULL);
INSERT INTO `tb_grade` VALUES (20220101136, 'K1001', 76, NULL);
INSERT INTO `tb_grade` VALUES (20220101094, 'K2004', 58, NULL);
INSERT INTO `tb_grade` VALUES (20220101132, 'K2005', 44, NULL);
INSERT INTO `tb_grade` VALUES (20220101017, 'K5004', 50, NULL);
INSERT INTO `tb_grade` VALUES (20220101076, 'K5001', 76, NULL);
INSERT INTO `tb_grade` VALUES (20220101093, 'K5004', 71, NULL);
INSERT INTO `tb_grade` VALUES (20220101054, 'K5002', 100, NULL);
INSERT INTO `tb_grade` VALUES (20220101167, 'K4006', 99, NULL);
INSERT INTO `tb_grade` VALUES (20220101108, 'K3004', 98, NULL);
INSERT INTO `tb_grade` VALUES (20220101098, 'K3005', 80, NULL);
INSERT INTO `tb_grade` VALUES (20220101175, 'K3002', 68, NULL);
INSERT INTO `tb_grade` VALUES (20220101029, 'K4002', 81, NULL);
INSERT INTO `tb_grade` VALUES (20220101112, 'K1007', 53, NULL);
INSERT INTO `tb_grade` VALUES (20220101066, 'K5004', 53, NULL);
INSERT INTO `tb_grade` VALUES (20220101068, 'K5001', 82, NULL);
INSERT INTO `tb_grade` VALUES (20220101174, 'K2007', 60, NULL);
INSERT INTO `tb_grade` VALUES (20220101188, 'K1007', 51, NULL);
INSERT INTO `tb_grade` VALUES (20220101055, 'K5005', 70, NULL);
INSERT INTO `tb_grade` VALUES (20220101117, 'K3005', 56, NULL);
INSERT INTO `tb_grade` VALUES (20220101155, 'K4001', 81, NULL);
INSERT INTO `tb_grade` VALUES (20220101078, 'K3002', 51, NULL);
INSERT INTO `tb_grade` VALUES (20220101145, 'K1002', 70, NULL);
INSERT INTO `tb_grade` VALUES (20220101057, 'K3005', 54, NULL);
INSERT INTO `tb_grade` VALUES (20220101124, 'K2006', 87, NULL);
INSERT INTO `tb_grade` VALUES (20220101013, 'K4002', 60, NULL);
INSERT INTO `tb_grade` VALUES (20220101109, 'K4002', 51, NULL);
INSERT INTO `tb_grade` VALUES (20220101045, 'K4002', 74, NULL);
INSERT INTO `tb_grade` VALUES (20220101186, 'K3005', 97, NULL);
INSERT INTO `tb_grade` VALUES (20220101008, 'K2007', 90, NULL);
INSERT INTO `tb_grade` VALUES (20220101030, 'K2002', 41, NULL);
INSERT INTO `tb_grade` VALUES (20220101007, 'K2002', 68, NULL);
INSERT INTO `tb_grade` VALUES (20220101051, 'K4004', 84, NULL);
INSERT INTO `tb_grade` VALUES (20220101055, 'K1001', 95, NULL);
INSERT INTO `tb_grade` VALUES (20220101059, 'K5001', 65, NULL);
INSERT INTO `tb_grade` VALUES (20220101028, 'K4001', 75, NULL);
INSERT INTO `tb_grade` VALUES (20220101079, 'K2007', 63, NULL);
INSERT INTO `tb_grade` VALUES (20220101063, 'K3002', 65, NULL);
INSERT INTO `tb_grade` VALUES (20220101194, 'K5001', 76, NULL);
INSERT INTO `tb_grade` VALUES (20220101183, 'K5001', 41, NULL);
INSERT INTO `tb_grade` VALUES (20220101183, 'K2007', 40, NULL);
INSERT INTO `tb_grade` VALUES (20220101167, 'K1001', 90, NULL);
INSERT INTO `tb_grade` VALUES (20220101128, 'K4003', 64, NULL);
INSERT INTO `tb_grade` VALUES (20220101064, 'K1006', 97, NULL);
INSERT INTO `tb_grade` VALUES (20220101162, 'K2004', 87, NULL);
INSERT INTO `tb_grade` VALUES (20220101016, 'K2004', 61, NULL);
INSERT INTO `tb_grade` VALUES (20220101015, 'K3002', 77, NULL);
INSERT INTO `tb_grade` VALUES (20220101045, 'K1006', 52, NULL);
INSERT INTO `tb_grade` VALUES (20220101104, 'K4006', 53, NULL);
INSERT INTO `tb_grade` VALUES (20220101027, 'K2003', 57, NULL);
INSERT INTO `tb_grade` VALUES (20220101114, 'K3001', 88, NULL);
INSERT INTO `tb_grade` VALUES (20220101151, 'K4004', 46, NULL);
INSERT INTO `tb_grade` VALUES (20220101196, 'K4002', 45, NULL);
INSERT INTO `tb_grade` VALUES (20220101155, 'K1002', 90, NULL);
INSERT INTO `tb_grade` VALUES (20220101002, 'K1003', 90, NULL);
INSERT INTO `tb_grade` VALUES (20220101122, 'K3003', 60, NULL);
INSERT INTO `tb_grade` VALUES (20220101091, 'K3005', 53, NULL);
INSERT INTO `tb_grade` VALUES (20220101044, 'K3004', 66, NULL);
INSERT INTO `tb_grade` VALUES (20220101143, 'K3001', 52, NULL);
INSERT INTO `tb_grade` VALUES (20220101089, 'K3002', 89, NULL);
INSERT INTO `tb_grade` VALUES (20220101189, 'K4005', 73, NULL);
INSERT INTO `tb_grade` VALUES (20220101199, 'K4002', 84, NULL);
INSERT INTO `tb_grade` VALUES (20220101024, 'K4004', 56, NULL);
INSERT INTO `tb_grade` VALUES (20220101152, 'K2001', 54, NULL);
INSERT INTO `tb_grade` VALUES (20220101151, 'K1004', 71, NULL);
INSERT INTO `tb_grade` VALUES (20220101048, 'K2004', 98, NULL);
INSERT INTO `tb_grade` VALUES (20220101091, 'K2003', 67, NULL);
INSERT INTO `tb_grade` VALUES (20220101020, 'K5005', 74, NULL);
INSERT INTO `tb_grade` VALUES (20220101105, 'K2001', 67, NULL);
INSERT INTO `tb_grade` VALUES (20220101074, 'K4006', 91, NULL);
INSERT INTO `tb_grade` VALUES (20220101133, 'K3002', 64, NULL);
INSERT INTO `tb_grade` VALUES (20220101135, 'K2007', 69, NULL);
INSERT INTO `tb_grade` VALUES (20220101097, 'K2006', 57, NULL);
INSERT INTO `tb_grade` VALUES (20220101190, 'K1004', 61, NULL);
INSERT INTO `tb_grade` VALUES (20220101079, 'K3001', 95, NULL);
INSERT INTO `tb_grade` VALUES (20220101009, 'K4006', 72, NULL);
INSERT INTO `tb_grade` VALUES (20220101087, 'K4003', 42, NULL);
INSERT INTO `tb_grade` VALUES (20220101049, 'K3003', 69, NULL);
INSERT INTO `tb_grade` VALUES (20220101053, 'K3001', 57, NULL);
INSERT INTO `tb_grade` VALUES (20220101152, 'K5001', 64, NULL);
INSERT INTO `tb_grade` VALUES (20220101101, 'K2003', 99, NULL);
INSERT INTO `tb_grade` VALUES (20220101179, 'K1002', 91, NULL);
INSERT INTO `tb_grade` VALUES (20220101059, 'K2004', 64, NULL);
INSERT INTO `tb_grade` VALUES (20220101085, 'K4002', 85, NULL);
INSERT INTO `tb_grade` VALUES (20220101004, 'K5004', 63, NULL);
INSERT INTO `tb_grade` VALUES (20220101130, 'K3001', 88, NULL);
INSERT INTO `tb_grade` VALUES (20220101190, 'K5002', 92, NULL);
INSERT INTO `tb_grade` VALUES (20220101001, 'K2007', 59, NULL);
INSERT INTO `tb_grade` VALUES (20220101096, 'K3001', 62, NULL);
INSERT INTO `tb_grade` VALUES (20220101172, 'K4006', 70, NULL);
INSERT INTO `tb_grade` VALUES (20220101104, 'K5002', 56, NULL);
INSERT INTO `tb_grade` VALUES (20220101091, 'K5003', 40, NULL);
INSERT INTO `tb_grade` VALUES (20220101139, 'K4006', 99, NULL);
INSERT INTO `tb_grade` VALUES (20220101079, 'K2002', 57, NULL);
INSERT INTO `tb_grade` VALUES (20220101058, 'K5004', 70, NULL);
INSERT INTO `tb_grade` VALUES (20220101086, 'K2003', 97, NULL);
INSERT INTO `tb_grade` VALUES (20220101128, 'K3004', 84, NULL);
INSERT INTO `tb_grade` VALUES (20220101043, 'K3001', 93, NULL);
INSERT INTO `tb_grade` VALUES (20220101172, 'K4003', 85, NULL);
INSERT INTO `tb_grade` VALUES (20220101097, 'K3002', 73, NULL);
INSERT INTO `tb_grade` VALUES (20220101130, 'K5005', 50, NULL);
INSERT INTO `tb_grade` VALUES (20220101076, 'K3002', 85, NULL);
INSERT INTO `tb_grade` VALUES (20220101154, 'K2001', 42, NULL);
INSERT INTO `tb_grade` VALUES (20220101196, 'K1001', 95, NULL);
INSERT INTO `tb_grade` VALUES (20220101161, 'K4001', 76, NULL);
INSERT INTO `tb_grade` VALUES (20220101074, 'K3003', 99, NULL);
INSERT INTO `tb_grade` VALUES (20220101061, 'K5003', 94, NULL);
INSERT INTO `tb_grade` VALUES (20220101096, 'K2001', 72, NULL);
INSERT INTO `tb_grade` VALUES (20220101043, 'K5003', 79, NULL);
INSERT INTO `tb_grade` VALUES (20220101139, 'K5001', 61, NULL);
INSERT INTO `tb_grade` VALUES (20220101135, 'K2003', 47, NULL);
INSERT INTO `tb_grade` VALUES (20220101050, 'K5003', 86, NULL);
INSERT INTO `tb_grade` VALUES (20220101170, 'K5003', 64, NULL);
INSERT INTO `tb_grade` VALUES (20220101076, 'K2002', 97, NULL);
INSERT INTO `tb_grade` VALUES (20220101191, 'K3002', 75, NULL);
INSERT INTO `tb_grade` VALUES (20220101067, 'K2005', 51, NULL);
INSERT INTO `tb_grade` VALUES (20220101188, 'K3003', 96, NULL);
INSERT INTO `tb_grade` VALUES (20220101071, 'K3005', 81, NULL);
INSERT INTO `tb_grade` VALUES (20220101186, 'K5004', 72, NULL);
INSERT INTO `tb_grade` VALUES (20220101009, 'K1003', 98, NULL);
INSERT INTO `tb_grade` VALUES (20220101138, 'K5003', 97, NULL);
INSERT INTO `tb_grade` VALUES (20220101078, 'K3005', 71, NULL);
INSERT INTO `tb_grade` VALUES (20220101089, 'K5005', 74, NULL);
INSERT INTO `tb_grade` VALUES (20220101056, 'K1001', 46, NULL);
INSERT INTO `tb_grade` VALUES (20220101043, 'K3003', 64, NULL);
INSERT INTO `tb_grade` VALUES (20220101125, 'K2007', 43, NULL);
INSERT INTO `tb_grade` VALUES (20220101058, 'K1007', 47, NULL);
INSERT INTO `tb_grade` VALUES (20220101104, 'K5005', 79, NULL);
INSERT INTO `tb_grade` VALUES (20220101181, 'K2002', 78, NULL);
INSERT INTO `tb_grade` VALUES (20220101173, 'K1003', 69, NULL);
INSERT INTO `tb_grade` VALUES (20220101124, 'K5004', 46, NULL);
INSERT INTO `tb_grade` VALUES (20220101102, 'K3004', 86, NULL);
INSERT INTO `tb_grade` VALUES (20220101161, 'K4004', 45, NULL);
INSERT INTO `tb_grade` VALUES (20220101102, 'K1001', 44, NULL);
INSERT INTO `tb_grade` VALUES (20220101089, 'K1006', 53, NULL);
INSERT INTO `tb_grade` VALUES (20220101091, 'K5002', 74, NULL);
INSERT INTO `tb_grade` VALUES (20220101034, 'K4001', 52, NULL);
INSERT INTO `tb_grade` VALUES (20220101178, 'K1005', 68, NULL);
INSERT INTO `tb_grade` VALUES (20220101022, 'K1002', 60, NULL);
INSERT INTO `tb_grade` VALUES (20220101131, 'K1007', 60, NULL);
INSERT INTO `tb_grade` VALUES (20220101024, 'K4005', 82, NULL);
INSERT INTO `tb_grade` VALUES (20220101144, 'K1004', 75, NULL);
INSERT INTO `tb_grade` VALUES (20220101007, 'K2003', 59, NULL);
INSERT INTO `tb_grade` VALUES (20220101188, 'K1007', 58, NULL);
INSERT INTO `tb_grade` VALUES (20220101124, 'K3001', 91, NULL);
INSERT INTO `tb_grade` VALUES (20220101171, 'K1001', 73, NULL);
INSERT INTO `tb_grade` VALUES (20220101126, 'K1004', 63, NULL);
INSERT INTO `tb_grade` VALUES (20220101049, 'K5001', 79, NULL);
INSERT INTO `tb_grade` VALUES (20220101040, 'K5002', 63, NULL);
INSERT INTO `tb_grade` VALUES (20220101177, 'K5001', 70, NULL);
INSERT INTO `tb_grade` VALUES (20220101039, 'K2003', 45, NULL);
INSERT INTO `tb_grade` VALUES (20220101146, 'K4006', 72, NULL);
INSERT INTO `tb_grade` VALUES (20220101132, 'K2001', 60, NULL);
INSERT INTO `tb_grade` VALUES (20220101001, 'K3005', 81, NULL);
INSERT INTO `tb_grade` VALUES (20220101188, 'K4006', 74, NULL);
INSERT INTO `tb_grade` VALUES (20220101165, 'K3003', 79, NULL);
INSERT INTO `tb_grade` VALUES (20220101142, 'K1006', 89, NULL);
INSERT INTO `tb_grade` VALUES (20220101181, 'K5004', 40, NULL);
INSERT INTO `tb_grade` VALUES (20220101191, 'K1001', 81, NULL);
INSERT INTO `tb_grade` VALUES (20220101156, 'K3002', 48, NULL);
INSERT INTO `tb_grade` VALUES (20220101156, 'K2001', 49, NULL);
INSERT INTO `tb_grade` VALUES (20220101150, 'K2001', NULL, NULL);
INSERT INTO `tb_grade` VALUES (20220101156, 'K5004', NULL, NULL);
INSERT INTO `tb_grade` VALUES (20220101039, 'K1001', NULL, NULL);

-- ----------------------------
-- Table structure for tb_student
-- ----------------------------
DROP TABLE IF EXISTS `tb_student`;
CREATE TABLE `tb_student`  (
  `student_id` bigint(0) NOT NULL AUTO_INCREMENT COMMENT '学号',
  `student_name` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '姓名',
  `student_gender` enum('男','女') CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '性别',
  `student_height` smallint(0) UNSIGNED NULL DEFAULT NULL COMMENT '身高',
  `student_birthday` date NULL DEFAULT NULL COMMENT '出生日期',
  `class_id` char(5) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '班号',
  `student_phone` char(13) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '联系电话',
  PRIMARY KEY (`student_id`) USING BTREE,
  INDEX `fk_st_cl`(`class_id`) USING BTREE,
  CONSTRAINT `fk_st_cl` FOREIGN KEY (`class_id`) REFERENCES `tb_class` (`class_id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 20220101201 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tb_student
-- ----------------------------
INSERT INTO `tb_student` VALUES (20220101001, '曹杰宏', '男', 158, '2005-09-26', 'B4009', '141-5402-7823');
INSERT INTO `tb_student` VALUES (20220101002, '何宇宁', '女', 176, '2004-09-19', 'B4001', '769-842-5951');
INSERT INTO `tb_student` VALUES (20220101003, '潘嘉伦', '女', 173, '2005-11-10', 'B1015', '175-4460-0936');
INSERT INTO `tb_student` VALUES (20220101004, '谭睿', '女', 153, '2002-02-21', 'B1001', '28-7282-6419');
INSERT INTO `tb_student` VALUES (20220101005, '陆岚', '男', 174, '2005-02-15', 'B3003', '176-3255-2591');
INSERT INTO `tb_student` VALUES (20220101006, '朱子异', '女', 165, '2003-02-20', 'B5007', '163-7226-6158');
INSERT INTO `tb_student` VALUES (20220101007, '曹秀英', '女', 179, '2005-07-29', 'B5002', '137-6365-4834');
INSERT INTO `tb_student` VALUES (20220101008, '萧子韬', '女', 165, '2004-03-10', 'B4007', '28-0662-5680');
INSERT INTO `tb_student` VALUES (20220101009, '龚晓明', '男', 179, '2004-07-22', 'B4009', '177-8511-7488');
INSERT INTO `tb_student` VALUES (20220101010, '许云熙', '男', 179, '2003-12-14', 'B4008', '769-577-3239');
INSERT INTO `tb_student` VALUES (20220101011, '马子异', '男', 146, '2005-08-24', 'B4007', '132-7319-4472');
INSERT INTO `tb_student` VALUES (20220101012, '卢安琪', '男', 166, '2004-09-12', 'B4001', '21-008-8508');
INSERT INTO `tb_student` VALUES (20220101013, '常云熙', '男', 155, '2002-11-03', 'B2002', '21-155-7266');
INSERT INTO `tb_student` VALUES (20220101014, '徐震南', '女', 156, '2004-06-12', 'B4004', '184-6277-1788');
INSERT INTO `tb_student` VALUES (20220101015, '余詩涵', '男', 162, '2003-12-24', 'B1008', '134-5166-0350');
INSERT INTO `tb_student` VALUES (20220101016, '张宇宁', '女', 176, '2004-05-10', 'B4007', '183-5946-9849');
INSERT INTO `tb_student` VALUES (20220101017, '薛秀英', '男', 145, '2005-01-07', 'B5005', '171-0182-6782');
INSERT INTO `tb_student` VALUES (20220101018, '史晓明', '男', 158, '2003-08-24', 'B1003', '28-3114-9024');
INSERT INTO `tb_student` VALUES (20220101019, '邓云熙', '女', 152, '2005-08-17', 'B4007', '193-4509-2367');
INSERT INTO `tb_student` VALUES (20220101020, '姚杰宏', '女', 148, '2004-03-01', 'B1015', '755-0442-8195');
INSERT INTO `tb_student` VALUES (20220101021, '吴嘉伦', '男', 156, '2002-12-26', 'B4007', '760-659-9567');
INSERT INTO `tb_student` VALUES (20220101022, '龙震南', '女', 185, '2002-09-22', 'B1015', '180-4637-2160');
INSERT INTO `tb_student` VALUES (20220101023, '段睿', '女', 152, '2004-03-29', 'B1001', '130-3352-6121');
INSERT INTO `tb_student` VALUES (20220101024, '黄安琪', '女', 178, '2003-05-30', 'B1014', '20-8306-4749');
INSERT INTO `tb_student` VALUES (20220101025, '贾子韬', '男', 170, '2003-12-02', 'B4004', '134-8916-5452');
INSERT INTO `tb_student` VALUES (20220101026, '秦安琪', '女', 186, '2003-06-17', 'B3002', '181-6472-7121');
INSERT INTO `tb_student` VALUES (20220101027, '任岚', '女', 149, '2005-10-24', 'B4004', '146-1401-6887');
INSERT INTO `tb_student` VALUES (20220101028, '戴致远', '女', 161, '2002-06-18', 'B5003', '176-0100-5041');
INSERT INTO `tb_student` VALUES (20220101029, '董秀英', '男', 182, '2002-08-18', 'B4005', '141-1148-6261');
INSERT INTO `tb_student` VALUES (20220101030, '唐嘉伦', '男', 180, '2003-07-28', 'B4005', '10-219-8570');
INSERT INTO `tb_student` VALUES (20220101031, '莫震南', '男', 150, '2005-01-01', 'B5006', '131-2943-4754');
INSERT INTO `tb_student` VALUES (20220101032, '袁嘉伦', '女', 170, '2004-09-05', 'B4001', '21-763-7932');
INSERT INTO `tb_student` VALUES (20220101033, '何詩涵', '男', 158, '2002-11-27', 'B1005', '148-4894-0174');
INSERT INTO `tb_student` VALUES (20220101034, '吴子异', '男', 170, '2002-02-14', 'B4007', '167-8477-9728');
INSERT INTO `tb_student` VALUES (20220101035, '陶嘉伦', '男', 148, '2005-04-18', 'B1013', '10-3434-6043');
INSERT INTO `tb_student` VALUES (20220101036, '姚杰宏', '女', 165, '2005-07-24', 'B1012', '769-262-4373');
INSERT INTO `tb_student` VALUES (20220101037, '杜子异', '女', 168, '2002-01-31', 'B1015', '132-5005-2504');
INSERT INTO `tb_student` VALUES (20220101038, '叶詩涵', '男', 169, '2002-06-24', 'B2006', '760-0308-7039');
INSERT INTO `tb_student` VALUES (20220101039, '江睿', '女', 179, '2002-10-27', 'B2002', '161-0190-8468');
INSERT INTO `tb_student` VALUES (20220101040, '魏秀英', '男', 160, '2002-02-22', 'B4001', '21-5337-5843');
INSERT INTO `tb_student` VALUES (20220101041, '戴晓明', '男', 160, '2002-05-30', 'B1013', '189-5297-1631');
INSERT INTO `tb_student` VALUES (20220101042, '林宇宁', '女', 184, '2003-01-07', 'B1009', '28-792-1389');
INSERT INTO `tb_student` VALUES (20220101043, '孟子异', '女', 159, '2005-04-03', 'B2009', '760-854-9095');
INSERT INTO `tb_student` VALUES (20220101044, '苏致远', '男', 164, '2004-08-04', 'B2001', '20-606-9258');
INSERT INTO `tb_student` VALUES (20220101045, '于秀英', '女', 155, '2002-05-06', 'B1005', '195-0383-0964');
INSERT INTO `tb_student` VALUES (20220101046, '秦云熙', '男', 154, '2002-10-10', 'B3002', '173-0105-9316');
INSERT INTO `tb_student` VALUES (20220101047, '郭晓明', '女', 158, '2004-03-17', 'B5005', '769-705-6321');
INSERT INTO `tb_student` VALUES (20220101048, '罗秀英', '女', 187, '2002-01-01', 'B1011', '181-7621-3356');
INSERT INTO `tb_student` VALUES (20220101049, '曹杰宏', '男', 150, '2005-03-29', 'B1011', '188-7935-7222');
INSERT INTO `tb_student` VALUES (20220101050, '顾岚', '女', 168, '2005-06-18', 'B5003', '769-9274-7974');
INSERT INTO `tb_student` VALUES (20220101051, '贾子异', '男', 156, '2002-03-01', 'B3001', '28-4989-0387');
INSERT INTO `tb_student` VALUES (20220101052, '钱杰宏', '女', 150, '2003-10-27', 'B3001', '160-4146-3539');
INSERT INTO `tb_student` VALUES (20220101053, '苏詩涵', '女', 166, '2002-05-30', 'B2007', '20-264-6786');
INSERT INTO `tb_student` VALUES (20220101054, '薛秀英', '女', 146, '2005-04-09', 'B5005', '147-2891-8645');
INSERT INTO `tb_student` VALUES (20220101055, '余宇宁', '男', 160, '2004-05-17', 'B5001', '183-5949-5239');
INSERT INTO `tb_student` VALUES (20220101056, '彭云熙', '女', 152, '2003-12-24', 'B2004', '195-2240-9459');
INSERT INTO `tb_student` VALUES (20220101057, '夏子韬', '男', 169, '2004-05-08', 'B1014', '755-9336-1919');
INSERT INTO `tb_student` VALUES (20220101058, '朱晓明', '女', 146, '2005-10-26', 'B1014', '21-5374-6721');
INSERT INTO `tb_student` VALUES (20220101059, '余宇宁', '男', 185, '2004-09-03', 'B5007', '178-6466-7441');
INSERT INTO `tb_student` VALUES (20220101060, '罗杰宏', '女', 157, '2002-12-08', 'B5001', '20-1433-1054');
INSERT INTO `tb_student` VALUES (20220101061, '侯秀英', '男', 154, '2003-06-19', 'B3002', '21-400-6033');
INSERT INTO `tb_student` VALUES (20220101062, '高詩涵', '女', 182, '2005-12-02', 'B3001', '136-4523-2522');
INSERT INTO `tb_student` VALUES (20220101063, '张安琪', '男', 149, '2005-01-31', 'B4003', '187-7776-8509');
INSERT INTO `tb_student` VALUES (20220101064, '姜子异', '女', 186, '2002-06-30', 'B4004', '769-510-7131');
INSERT INTO `tb_student` VALUES (20220101065, '朱宇宁', '女', 146, '2004-04-13', 'B2009', '145-3156-1079');
INSERT INTO `tb_student` VALUES (20220101066, '梁嘉伦', '女', 154, '2004-08-24', 'B4003', '137-3488-0313');
INSERT INTO `tb_student` VALUES (20220101067, '史睿', '男', 185, '2002-10-09', 'B1003', '28-9404-9853');
INSERT INTO `tb_student` VALUES (20220101068, '郝詩涵', '男', 152, '2002-11-04', 'B2009', '179-7487-8955');
INSERT INTO `tb_student` VALUES (20220101069, '谢嘉伦', '男', 178, '2003-08-30', 'B4002', '755-900-6229');
INSERT INTO `tb_student` VALUES (20220101070, '汪詩涵', '男', 178, '2004-12-03', 'B1011', '20-7414-2542');
INSERT INTO `tb_student` VALUES (20220101071, '林嘉伦', '男', 187, '2005-04-17', 'B2007', '760-634-5363');
INSERT INTO `tb_student` VALUES (20220101072, '郝云熙', '女', 178, '2005-07-17', 'B5003', '28-840-9129');
INSERT INTO `tb_student` VALUES (20220101073, '秦秀英', '男', 171, '2003-04-01', 'B3001', '187-3059-8039');
INSERT INTO `tb_student` VALUES (20220101074, '沈安琪', '女', 148, '2002-09-12', 'B1011', '184-8500-3062');
INSERT INTO `tb_student` VALUES (20220101075, '高云熙', '女', 155, '2003-05-13', 'B4003', '136-2316-0740');
INSERT INTO `tb_student` VALUES (20220101076, '史子异', '男', 161, '2004-08-05', 'B4002', '755-7586-8917');
INSERT INTO `tb_student` VALUES (20220101077, '郑睿', '女', 151, '2002-06-07', 'B1006', '760-8519-0525');
INSERT INTO `tb_student` VALUES (20220101078, '武嘉伦', '男', 185, '2005-05-25', 'B2008', '20-3122-8403');
INSERT INTO `tb_student` VALUES (20220101079, '段晓明', '男', 154, '2004-03-19', 'B1003', '164-1902-6401');
INSERT INTO `tb_student` VALUES (20220101080, '沈璐', '女', 183, '2002-08-08', 'B5008', '20-770-7412');
INSERT INTO `tb_student` VALUES (20220101081, '严致远', '男', 166, '2003-11-09', 'B1004', '760-077-9228');
INSERT INTO `tb_student` VALUES (20220101082, '丁岚', '男', 164, '2002-09-15', 'B1007', '159-4336-5862');
INSERT INTO `tb_student` VALUES (20220101083, '韩安琪', '男', 176, '2003-09-04', 'B4005', '10-3960-9890');
INSERT INTO `tb_student` VALUES (20220101084, '何子韬', '女', 185, '2003-09-25', 'B3003', '28-1627-1496');
INSERT INTO `tb_student` VALUES (20220101085, '孟晓明', '男', 168, '2004-11-22', 'B4008', '10-6743-4290');
INSERT INTO `tb_student` VALUES (20220101086, '唐云熙', '男', 187, '2004-12-16', 'B1009', '161-9039-7848');
INSERT INTO `tb_student` VALUES (20220101087, '程嘉伦', '女', 178, '2003-09-24', 'B1007', '182-7836-4321');
INSERT INTO `tb_student` VALUES (20220101088, '黄子韬', '男', 147, '2005-10-17', 'B2008', '143-5815-9273');
INSERT INTO `tb_student` VALUES (20220101089, '彭宇宁', '女', 180, '2003-03-30', 'B3001', '183-8415-5963');
INSERT INTO `tb_student` VALUES (20220101090, '卢宇宁', '女', 149, '2002-10-20', 'B4004', '10-109-7344');
INSERT INTO `tb_student` VALUES (20220101091, '廖子异', '男', 182, '2004-06-23', 'B1010', '20-319-5782');
INSERT INTO `tb_student` VALUES (20220101092, '傅安琪', '女', 183, '2003-02-12', 'B1002', '10-9563-6372');
INSERT INTO `tb_student` VALUES (20220101093, '周致远', '女', 155, '2002-03-26', 'B2004', '179-5215-7888');
INSERT INTO `tb_student` VALUES (20220101094, '胡杰宏', '女', 153, '2002-12-27', 'B2002', '21-940-1903');
INSERT INTO `tb_student` VALUES (20220101095, '戴致远', '女', 157, '2003-11-02', 'B3003', '20-207-0539');
INSERT INTO `tb_student` VALUES (20220101096, '卢岚', '女', 152, '2002-04-10', 'B4005', '21-1408-5288');
INSERT INTO `tb_student` VALUES (20220101097, '方云熙', '男', 165, '2003-03-13', 'B1012', '760-742-7127');
INSERT INTO `tb_student` VALUES (20220101098, '郝璐', '女', 163, '2005-08-26', 'B1001', '163-3858-2022');
INSERT INTO `tb_student` VALUES (20220101099, '史子异', '女', 184, '2005-02-06', 'B1007', '188-3323-4758');
INSERT INTO `tb_student` VALUES (20220101100, '韩嘉伦', '女', 185, '2005-08-19', 'B2002', '20-2870-6630');
INSERT INTO `tb_student` VALUES (20220101101, '崔秀英', '女', 168, '2002-06-28', 'B4006', '182-2071-2819');
INSERT INTO `tb_student` VALUES (20220101102, '崔宇宁', '女', 153, '2003-03-10', 'B5006', '760-972-9268');
INSERT INTO `tb_student` VALUES (20220101103, '蒋嘉伦', '女', 179, '2003-05-02', 'B1011', '28-696-3576');
INSERT INTO `tb_student` VALUES (20220101104, '高子韬', '男', 180, '2002-11-26', 'B4006', '167-9895-1918');
INSERT INTO `tb_student` VALUES (20220101105, '冯安琪', '女', 162, '2004-09-07', 'B4007', '179-1115-7258');
INSERT INTO `tb_student` VALUES (20220101106, '汤致远', '女', 180, '2004-08-11', 'B5006', '28-9615-1880');
INSERT INTO `tb_student` VALUES (20220101107, '于睿', '男', 177, '2005-08-28', 'B1001', '755-4365-0334');
INSERT INTO `tb_student` VALUES (20220101108, '汪璐', '女', 166, '2003-05-16', 'B2006', '28-7611-0780');
INSERT INTO `tb_student` VALUES (20220101109, '陈璐', '女', 146, '2004-06-03', 'B2009', '173-9632-7667');
INSERT INTO `tb_student` VALUES (20220101110, '崔安琪', '男', 147, '2004-06-06', 'B4006', '181-8102-7635');
INSERT INTO `tb_student` VALUES (20220101111, '邵岚', '男', 185, '2003-11-17', 'B3003', '760-6415-8108');
INSERT INTO `tb_student` VALUES (20220101112, '沈杰宏', '女', 182, '2002-06-18', 'B2007', '769-8183-9603');
INSERT INTO `tb_student` VALUES (20220101113, '阎晓明', '男', 159, '2005-09-10', 'B1013', '172-2211-3287');
INSERT INTO `tb_student` VALUES (20220101114, '莫宇宁', '男', 178, '2005-09-30', 'B1006', '20-0635-5730');
INSERT INTO `tb_student` VALUES (20220101115, '唐璐', '男', 178, '2004-04-25', 'B1014', '137-5981-8634');
INSERT INTO `tb_student` VALUES (20220101116, '唐安琪', '男', 156, '2005-03-25', 'B1013', '20-974-0259');
INSERT INTO `tb_student` VALUES (20220101117, '石杰宏', '男', 147, '2004-05-06', 'B4002', '144-5442-7111');
INSERT INTO `tb_student` VALUES (20220101118, '郑詩涵', '男', 153, '2004-03-02', 'B1014', '769-407-0571');
INSERT INTO `tb_student` VALUES (20220101119, '潘云熙', '男', 166, '2002-11-22', 'B1010', '161-7282-1561');
INSERT INTO `tb_student` VALUES (20220101120, '余睿', '女', 166, '2003-06-10', 'B4009', '199-0035-1711');
INSERT INTO `tb_student` VALUES (20220101121, '郑致远', '女', 151, '2004-09-10', 'B2001', '146-4269-1890');
INSERT INTO `tb_student` VALUES (20220101122, '熊璐', '男', 150, '2003-08-13', 'B1012', '769-5094-2462');
INSERT INTO `tb_student` VALUES (20220101123, '潘岚', '男', 178, '2005-02-04', 'B1015', '755-6104-1784');
INSERT INTO `tb_student` VALUES (20220101124, '任睿', '女', 172, '2002-01-05', 'B1008', '191-2681-6242');
INSERT INTO `tb_student` VALUES (20220101125, '郑子异', '男', 150, '2004-05-27', 'B1002', '755-8069-2614');
INSERT INTO `tb_student` VALUES (20220101126, '田岚', '女', 152, '2002-07-26', 'B3002', '28-2661-6649');
INSERT INTO `tb_student` VALUES (20220101127, '尹秀英', '男', 174, '2004-08-06', 'B4002', '153-0366-7273');
INSERT INTO `tb_student` VALUES (20220101128, '石震南', '男', 165, '2005-06-09', 'B2003', '21-5768-5545');
INSERT INTO `tb_student` VALUES (20220101129, '韦岚', '女', 164, '2003-05-11', 'B1012', '755-5216-3025');
INSERT INTO `tb_student` VALUES (20220101130, '黎云熙', '男', 180, '2005-04-20', 'B1013', '143-1554-0861');
INSERT INTO `tb_student` VALUES (20220101131, '戴詩涵', '男', 167, '2003-11-09', 'B1005', '760-9175-8296');
INSERT INTO `tb_student` VALUES (20220101132, '魏子异', '男', 153, '2004-03-05', 'B3003', '177-3189-5391');
INSERT INTO `tb_student` VALUES (20220101133, '薛杰宏', '男', 150, '2005-02-12', 'B2007', '163-4396-1918');
INSERT INTO `tb_student` VALUES (20220101134, '魏云熙', '女', 159, '2005-12-25', 'B5006', '139-2191-4686');
INSERT INTO `tb_student` VALUES (20220101135, '陶子韬', '男', 166, '2002-08-06', 'B5006', '176-1501-4151');
INSERT INTO `tb_student` VALUES (20220101136, '蒋嘉伦', '女', 169, '2005-12-17', 'B4004', '156-2310-9407');
INSERT INTO `tb_student` VALUES (20220101137, '于詩涵', '男', 154, '2005-04-21', 'B2006', '196-7786-2985');
INSERT INTO `tb_student` VALUES (20220101138, '林子韬', '男', 149, '2005-05-03', 'B3003', '162-9678-1051');
INSERT INTO `tb_student` VALUES (20220101139, '曹秀英', '女', 162, '2002-05-15', 'B4008', '149-6339-3163');
INSERT INTO `tb_student` VALUES (20220101140, '余嘉伦', '男', 163, '2003-12-01', 'B2003', '760-8496-5210');
INSERT INTO `tb_student` VALUES (20220101141, '汤子异', '女', 174, '2002-10-08', 'B1008', '147-4654-9552');
INSERT INTO `tb_student` VALUES (20220101142, '袁震南', '男', 156, '2003-05-13', 'B3003', '144-0276-9765');
INSERT INTO `tb_student` VALUES (20220101143, '梁子韬', '女', 171, '2002-05-24', 'B1008', '769-8712-8132');
INSERT INTO `tb_student` VALUES (20220101144, '何秀英', '男', 154, '2003-10-26', 'B3002', '169-7575-5418');
INSERT INTO `tb_student` VALUES (20220101145, '陈云熙', '女', 170, '2003-08-21', 'B4006', '135-8882-0060');
INSERT INTO `tb_student` VALUES (20220101146, '吕致远', '女', 159, '2005-01-17', 'B4008', '20-336-5962');
INSERT INTO `tb_student` VALUES (20220101147, '丁杰宏', '男', 158, '2003-11-17', 'B1005', '154-9989-7978');
INSERT INTO `tb_student` VALUES (20220101148, '秦云熙', '男', 152, '2005-11-23', 'B1015', '188-2485-2141');
INSERT INTO `tb_student` VALUES (20220101149, '郝秀英', '女', 150, '2003-05-30', 'B5002', '20-846-1362');
INSERT INTO `tb_student` VALUES (20220101150, '杨岚', '男', 153, '2005-01-05', 'B5003', '144-0598-0855');
INSERT INTO `tb_student` VALUES (20220101151, '姚嘉伦', '男', 181, '2004-08-04', 'B5004', '760-6278-0859');
INSERT INTO `tb_student` VALUES (20220101152, '萧子韬', '男', 169, '2002-04-04', 'B5003', '196-6812-6796');
INSERT INTO `tb_student` VALUES (20220101153, '严詩涵', '男', 149, '2002-12-31', 'B1011', '28-063-7724');
INSERT INTO `tb_student` VALUES (20220101154, '黄子韬', '女', 148, '2004-01-23', 'B4007', '169-3038-9016');
INSERT INTO `tb_student` VALUES (20220101155, '韦詩涵', '男', 162, '2005-03-01', 'B2006', '20-205-6817');
INSERT INTO `tb_student` VALUES (20220101156, '方杰宏', '女', 174, '2004-01-30', 'B2005', '148-2645-0815');
INSERT INTO `tb_student` VALUES (20220101157, '范宇宁', '女', 180, '2003-10-03', 'B2006', '769-9618-9851');
INSERT INTO `tb_student` VALUES (20220101158, '唐云熙', '女', 172, '2002-05-08', 'B2003', '769-319-9952');
INSERT INTO `tb_student` VALUES (20220101159, '程宇宁', '男', 153, '2003-10-29', 'B2008', '142-8701-7219');
INSERT INTO `tb_student` VALUES (20220101160, '罗子异', '男', 169, '2004-04-30', 'B2003', '760-4598-2509');
INSERT INTO `tb_student` VALUES (20220101161, '傅睿', '男', 173, '2003-02-24', 'B1014', '755-5983-3269');
INSERT INTO `tb_student` VALUES (20220101162, '秦子韬', '女', 185, '2003-05-16', 'B1007', '156-3782-2220');
INSERT INTO `tb_student` VALUES (20220101163, '段岚', '男', 176, '2005-02-19', 'B1012', '21-2163-0573');
INSERT INTO `tb_student` VALUES (20220101164, '黎云熙', '男', 163, '2005-07-28', 'B1002', '181-1954-8924');
INSERT INTO `tb_student` VALUES (20220101165, '钱晓明', '男', 187, '2004-12-22', 'B1007', '760-369-6496');
INSERT INTO `tb_student` VALUES (20220101166, '周詩涵', '女', 151, '2002-10-31', 'B2002', '21-3439-1480');
INSERT INTO `tb_student` VALUES (20220101167, '卢子异', '女', 147, '2003-10-19', 'B5002', '10-082-1719');
INSERT INTO `tb_student` VALUES (20220101168, '常子韬', '女', 186, '2003-01-07', 'B2007', '148-8519-0994');
INSERT INTO `tb_student` VALUES (20220101169, '武詩涵', '男', 168, '2003-12-12', 'B1007', '21-3220-3970');
INSERT INTO `tb_student` VALUES (20220101170, '孔岚', '男', 156, '2002-09-12', 'B4004', '755-495-8384');
INSERT INTO `tb_student` VALUES (20220101171, '廖云熙', '男', 178, '2003-11-19', 'B2003', '178-4756-6854');
INSERT INTO `tb_student` VALUES (20220101172, '何璐', '男', 173, '2004-06-16', 'B1006', '20-6657-6151');
INSERT INTO `tb_student` VALUES (20220101173, '叶宇宁', '女', 161, '2005-02-21', 'B3003', '20-8825-5098');
INSERT INTO `tb_student` VALUES (20220101174, '曹秀英', '男', 187, '2004-04-05', 'B5002', '198-2241-9751');
INSERT INTO `tb_student` VALUES (20220101175, '董睿', '男', 169, '2005-05-29', 'B1004', '180-8891-0018');
INSERT INTO `tb_student` VALUES (20220101176, '尹子韬', '男', 156, '2002-09-15', 'B4006', '28-9547-4207');
INSERT INTO `tb_student` VALUES (20220101177, '廖岚', '女', 175, '2004-03-05', 'B2003', '10-469-2219');
INSERT INTO `tb_student` VALUES (20220101178, '钱嘉伦', '女', 170, '2005-08-04', 'B2004', '28-885-1222');
INSERT INTO `tb_student` VALUES (20220101179, '傅睿', '女', 151, '2004-01-24', 'B5005', '28-9683-1101');
INSERT INTO `tb_student` VALUES (20220101180, '蔡云熙', '女', 186, '2004-03-25', 'B1010', '760-361-3285');
INSERT INTO `tb_student` VALUES (20220101181, '梁安琪', '女', 177, '2002-02-02', 'B5008', '769-8135-7035');
INSERT INTO `tb_student` VALUES (20220101182, '朱晓明', '女', 168, '2002-02-10', 'B3001', '755-490-2260');
INSERT INTO `tb_student` VALUES (20220101183, '萧云熙', '女', 152, '2003-06-28', 'B4008', '760-5633-1358');
INSERT INTO `tb_student` VALUES (20220101184, '彭晓明', '女', 180, '2005-09-04', 'B4008', '149-4403-4360');
INSERT INTO `tb_student` VALUES (20220101185, '苏安琪', '女', 166, '2002-10-01', 'B2003', '198-3215-1142');
INSERT INTO `tb_student` VALUES (20220101186, '何云熙', '女', 153, '2004-06-21', 'B1010', '21-5475-0961');
INSERT INTO `tb_student` VALUES (20220101187, '武睿', '女', 161, '2003-03-07', 'B1010', '186-1842-2554');
INSERT INTO `tb_student` VALUES (20220101188, '蔡睿', '男', 155, '2002-11-13', 'B1002', '135-8746-3800');
INSERT INTO `tb_student` VALUES (20220101189, '石晓明', '女', 166, '2005-05-27', 'B5006', '167-8946-0551');
INSERT INTO `tb_student` VALUES (20220101190, '冯詩涵', '男', 175, '2002-12-21', 'B1012', '28-2817-5182');
INSERT INTO `tb_student` VALUES (20220101191, '高璐', '女', 174, '2004-07-01', 'B4009', '21-402-2641');
INSERT INTO `tb_student` VALUES (20220101192, '任致远', '女', 173, '2003-10-09', 'B5005', '157-2625-7450');
INSERT INTO `tb_student` VALUES (20220101193, '曾詩涵', '男', 166, '2003-05-30', 'B1002', '21-580-4054');
INSERT INTO `tb_student` VALUES (20220101194, '严璐', '男', 174, '2004-08-19', 'B1004', '28-044-2576');
INSERT INTO `tb_student` VALUES (20220101195, '阎震南', '女', 167, '2003-12-10', 'B4005', '21-473-2400');
INSERT INTO `tb_student` VALUES (20220101196, '宋晓明', '女', 162, '2002-09-02', 'B1010', '755-0140-0411');
INSERT INTO `tb_student` VALUES (20220101197, '何子异', '女', 172, '2004-04-06', 'B4003', '755-911-3230');
INSERT INTO `tb_student` VALUES (20220101198, '彭嘉伦', '男', 154, '2005-03-11', 'B5001', '769-1720-8196');
INSERT INTO `tb_student` VALUES (20220101199, '余宇宁', '女', 166, '2002-04-11', 'B3001', '10-7132-3228');
INSERT INTO `tb_student` VALUES (20220101200, '苏嘉伦', '女', 146, '2004-12-07', 'B5006', '194-8826-5258');

SET FOREIGN_KEY_CHECKS = 1;
