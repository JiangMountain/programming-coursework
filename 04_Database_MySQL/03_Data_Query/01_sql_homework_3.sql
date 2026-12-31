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

DESC tb_class;

SHOW CREATE TABLE tb_class;

RENAME TABLE 	tb_class TO tb_banji;
SHOW TABLES;

ALTER TABLE tb_banji;
ADD class_size INT;

DESC tb_banji;

ALTER TABLE tb_student
ADD CONSTRAINT uq_phone UNIQUE(student_phone);

DESC tb_student;

ALTER TABLE tb_banji
CHANGE class_size class_scale INT;

DESC tb_banji;

ALTER TABLE tb_banji
MODIFY class_scale INT AFTER class_name;

DESC tb_banji;


ALTER TABLE tb_banji
DROP class_scale;

DESC tb_banji;

DROP TABLE tb_department;
SHOW TABLES;

CREATE TABLE IF NOT EXISTS tb_department(
    department_id CHAR(3) NOT NULL PRIMARY KEY,
    department_name VARCHAR(50) NOT NULL,
    department_phone VARCHAR(11) NULL,
    department_address VARCHAR(50) NULL
);

INSERT INTO tb_department(department_id, department_name)
VALUES ('X01', '计算机系');

INSERT INTO tb_banji(class_id,class_name,department_id)
VALUES ('B4009', '电子信息工程专本2班', 'X01');

SELECT * FROM tb_banji;


INSERT INTO tb_student(  
		student_name,
    student_gender,
    student_height,
    student_birthday,
    class_id,
    student_phone
)
VALUES(
    '江',
    'female',
    185,
    '2005-01-01',
    'B4009',
    '13800000000'
);

SELECT * FROM tb_student;

INSERT INTO tb_department(department_id, department_name)
VALUES ('X02', '传媒学院');

INSERT INTO tb_banji(class_id, class_name, department_id)
VALUES
('B4001', '人工智能专本1班', 'X01'),
('B1015', '数字媒体3班', 'X02'),
('B3003', '物联网4班', 'X01'),
('B7025', '动画传媒2班', 'X02');

SELECT * FROM tb_banji;



INSERT INTO tb_student(
    student_name,
    student_gender,
    student_height,
    student_birthday,
    class_id,
    student_phone
)
VALUES
('曹杰宏','male',168,'2005-09-26','B4001','141-5402-7823'),
('马子毅','male',176,'2004-10-11','B1015','789-8545-6417'),
('卢兰','female',157,'2002-05-17','B3003','128-7319-4428'),
('黄小明','male',185,'2000-03-22','B4001','135-8564-2001'),
('吴菲菲','female',165,'2001-08-18','B7025','118-6565-8989');

SELECT * FROM tb_student;


UPDATE tb_student
SET student_birthday = '1999-12-28', class_id = 'B7025'
WHERE student_name = '马子毅';

SELECT * FROM tb_student;


DELETE FROM tb_student
WHERE student_name = '卢兰';

SELECT * FROM tb_student;

