CREATE TABLE `employee`
(
	`emp_id` INT PRIMARY KEY,
    `name` VARCHAR(20),
    `birth_day` DATE,
    `sex` VARCHAR(1),
    `salary` INT,
    `branch_id` INT,
    `sup_id` INT
);
CREATE TABLE `branch`
(
	`branch_id` INT primary KEY,
    `branch_name` VARCHAR(20),
    `manager_id` INT,
    FOREIGN KEY (`manager_id`) REFERENCES `employee` (`emp_id`) ON DELETE SET NULL
);


CREATE TABLE `client`
(
	`client` INT PRIMARY KEY,
    `client_name` VARCHAR(20),
    `phone` INT
);

CREATE TABLE `works_with`
(
	`emp_id` INT,
    `client_id` INT,
    `total_sales` INT,
    primary key(`emp_id`,`client_id`),
    FOREIGN KEY(`emp_id`) REFERENCES `employee`(`emp_id`) ON DELETE CASCADE,
    FOREIGN KEY(`client_id`) REFERENCES `client`(`client`) ON DELETE CASCADE
);
ALTER TABLE `employee`
ADD FOREIGN KEY(`branch_id`)
REFERENCES `branch`(`branch_id`)
ON DELETE SET NULL;

ALTER TABLE `employee`
ADD FOREIGN KEY(`sup_id`)
REFERENCES `employee`(`emp_id`)
ON DELETE SET NULL;

INSERT INTO `employee` VALUES (206,'YELLOW','1998-10-08','F',50000,1,NULL); 
INSERT INTO `employee` VALUES (210 ,'blue','1925-11-10','f',84000,1,207);
INSERT INTO `branch` VALUES(3,'咨询',NULL);
SELECT *FROM `works_with`;
SELECT *FROM `client`;
SELECT *FROM `employee`;

UPDATE`branch`
SET `manager_id`=208
WHERE `branch_id`=3;
INSERT INTO `client` VALUES(400,'阿狗','254354335');
INSERT INTO `client` VALUES(401,'阿猫','25633899');
INSERT INTO `client` VALUES(402,'旺来','45354345');
INSERT INTO `client` VALUES(403,'露西','54354365');
INSERT INTO `client` VALUES(404,'艾瑞克','18783783');
INSERT INTO `works_with` VALUES(210,404,87940);

SELECT *FROM `employee` order by `salary`;
SELECT *FROM `employee` order by `salary` DESC LIMIT 3;
SELECT `name` FROM `employee`;

-- aggregate functions
SELECT COUNT(*) FROM `employee`
WHERE `birth_day`>1980 and `sex`='F';

SELECT AVG(`salary`) FROM `employee`;
SELECT SUM(`salary`) FROM `employee`;
SELECT MAX(`salary`) FROM `employee`;

-- LIKE
SELECT *FROM `employee`
WHERE `birth_day` LIKE '%12%';

-- 一元用法_ 代表一个字符 &是多个 

SELECT *FROM `client` 
WHERE `phone` like '%34%';

SELECT *FROM `client`
WHERE `client_name` like '阿%';

-- union:
-- 合并时select后面跟着的属性个数需相同，以及同为int 或data等等相同属性 
SELECT `name`
 FROM `employee`
UNION
SELECT `client_name` 
FROM `client`;

SELECT `name`,`emp_id`
FROM `employee`
UNION
SELECT `client`, `client_name`
FROM `client`;

-- as
SELECT `salary` as `money`
from `employee`
union
select `total_sales`
from `works_with`;

-- join
SELECT *from `branch`;

INSERT INTO `branch` values(4,'偷懒',null);

SELECT `emp_id`,`name`,`branch_name`
FROM `employee`
JOIN `branch`
ON `emp_id`=`manager_id`;

-- detail form
SELECT `emp_id`,`name`,`branch`.`branch_name`
FROM `employee` RIGHT JOIN `branch` -- LEFT OR RIGHT
ON `employee`.`emp_id`=`branch`.`manager_id`;

-- subquery
select `name` 
from `employee`
WHERE `emp_id`=
(
	select `manager_id`
	FROM `branch` 
	WHERE `branch_name`='研发'
);
select `name`
from `employee`
where emp_id in (
select `emp_id`
from `works_with`
where `total_sales` > '50000'
);