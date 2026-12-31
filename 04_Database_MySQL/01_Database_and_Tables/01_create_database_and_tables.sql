CREATE DATABASE practice_db
DEFAULT CHARACTER SET utf8
DEFAULT COLLATE utf8_bin;

SHOW DATABASES

ALTER DATABASE practice_db
DEFAULT CHARACTER SET gbk
DEFAULT COLLATE gbk_bin;

SHOW CREATE DATABASE practice_db;

DROP DATABASE IF EXISTS practice_db;

CREATE DATABASE db_study
DEFAULT CHARACTER SET gbk
DEFAULT COLLATE gbk_bin;

DROP DATABASE db_study;
SHOW CREATE DATABASE db_study;

ALTER DATABASE db_study
COLLATE utf8mb4_general_ci;

SHOW CREATE DATABASE db_study

USE db_study;

CREATE TABLE tb_department(
	department_id CHAR(3) NOT NULL PRIMARY KEY,
	department_name VARCHAR(50) NOT NULL,
	department_phone VARCHAR(11) NULL,
	department_address	VARCHAR(50) NULL
);

CREATE TABLE tb_class(
  class_id	CHAR(5) NOT NULL PRIMARY KEY,
	class_name VARCHAR(50) NOT NULL UNIQUE,
	department_id	CHAR(3),
	CONSTRAINT fk_cls_dept FOREIGN KEY(department_id) REFERENCES tb_department(department_id)
);

CREATE TABLE tb_student(
	student_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
	student_name	VARCHAR(20) NOT NULL,
	student_gender	ENUM('male','female'),
	student_height	SMALLINT CHECK(student_height BETWEEN 130 AND 230),
	student_birthday	DATE,
	class_id	CHAR(5),
	student_phone	CHAR(13) NOT NULL,
	FOREIGN KEY (class_id) REFERENCES tb_class(class_id)
);

CREATE TABLE tb_course(
	course_id	CHAR(5) NOT NULL PRIMARY KEY,
	course_name	VARCHAR(50) NOT NULL UNIQUE,
	course_type ENUM('公共必修课','公共选修课','专业基础课','专业选修课','集中实践课','拓展课'),
	course_credit	DOUBLE,
	course_describe	TEXT
);

SHOW TABLES;