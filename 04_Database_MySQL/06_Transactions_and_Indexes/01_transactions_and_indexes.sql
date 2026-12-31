use `sql`;
SET SQL_SAFE_UPDATES = 0; -- close security mod
create table `account`
(
	`id` int auto_increment primary key,
    `name` varchar(20),
    `money` int
);
insert into `account` values(null,'b',2000);
insert into `account` values(null,'a',2000);
select *from account;

delete from `account`;

start transaction;
-- inquery 
select *from account where name='a';
-- money-1000
update `account` set money =money-1000 where `name`='a';
--
update account set money= money+1000 where name ='b'; 
rollback;
commit;

-- 
select @@autocommit;
set @@autocommit=0;
--
commit;
-- 

create table cutomer(
	id int unsigned auto_increment,
    customer_no varchar(200),
    customer_name varchar(200),
    
    primary key(id),
    unique index uk_no(customer_no),
    key idx_name(customer_name),
    key idx_no_name(customer_no,customer_name)
);

show index from cutomer;
drop index idx_name on cutomer;