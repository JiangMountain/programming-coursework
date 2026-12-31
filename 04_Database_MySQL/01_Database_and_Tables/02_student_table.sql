create database `sql`; -- create new database
show databases;
-- drop database `sql`;
use `sql`;

-- create table
CREATE TABLE`student`
(
	`student_id` INT auto_increment,
    `name` VARCHAR(20),
    `major` VARCHAR(20),
    PRIMARY KEY(`student_id`)
);
DESCRIBE `student`;

DROP TABLE student; -- 删除表

-- modify,add data
ALTER TABLE `student` ADD gpa DECIMAL(3,2);
ALTER TABLE `student` DROP COLUMN gpa;
select * from `student`;-- 显示查询所有数据
select *from student where major='english'; -- 显示特定数据
delete from `student`;-- 删除数据，表结构保留

-- add data

INSERT INTO `student`(`name`,`major`)  VALUES('blue','math');
INSERT INTO  `student` VALUES(1,'red','math');
insert into `student`(`gpa`) values(3);
insert into `student` VALUES(5,'red','psycho');
DELETE FROM student WHERE student_id = 3; -- delete single data

-- modify,delete data
SELECT *FROM `student`;
SET SQL_SAFE_UPDATES = 0;
update `student`
SET `name`= 'grey' ,`major` = 'chinese'
WHERE `student_id` =3;

-- acquired data
SELECT `name` ,`major` FROM `student`;
SELECT *FROM `student` ORDER BY `gpa` LIMIT 3; -- 升序
SELECT *FROM `student` ORDER BY `gpa` DESC ; -- decrese
SELECT *FROM `student` LIMIT 2;

SELECT *FROM `student` WHERE `major`='math' and `gpa` >3;
SELECT *FROM `student` WHERE `major` IN ('math','chinese');