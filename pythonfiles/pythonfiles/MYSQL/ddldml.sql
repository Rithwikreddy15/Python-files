alter table ticket add severity varchar(10);
alter table ticket modify id int primary key;
alter table ticket modify issue varchar(100) not null;
insert into ticket values(2,'Maven access required','2026-03-21');
insert into ticket(id, issue) values (3,'Gradle access required');
insert into ticket(issue, id) values('Copilot access required',4);
select * from ticket;

insert into ticket values(6,'Cloud lab credentials not given','2026-3-26'),(7,'Coffee vending machine not working in cafeteria','2026-3-20');
alter table ticket drop severity;

select * from ticket;
select id,raised_on from ticket;
delete from ticket where raised_on is null;

update ticket set issue='slow network' where id=2;

update ticket set issue='slow cloud lab', raised_on='2026-03-21' where id=2;

select id,raised_on from ticket;

select id "ID", raised_on "Date", issue "Issue" from ticket;

select id 'ID', raised_on "Date", issue "Issue" from ticket;


select id "ID", raised_on "Date", issue as Issue from ticket;

select*from ticket where id=2 and raised_on='2026-03-21';

select*from ticket where id=1 or raised_on='2026-03-21';

select*from ticket where not raised_on='2026-03-21';

select * from ticket where raised_on is null;
select * from ticket where raised_on is not null;
select * from ticket where raised_on='null';

select*from ticket where id=1;
select*from ticket where id!=1;
select*from ticket where id<>1;
select*from ticket where id<=1;
select*from ticket where id>=1;

alter table ticket add severity int;

update ticket set severity=1;

select * from ticket;

select*from ticket where severity between 1 and 3;
select * from ticket where severity between 2 and 3;

select*from ticket where severity between 1 and 3;

select*from ticket where severity not between 1 and 3;

select*from ticket where issue like 'C%';

select * from ticket;

select*from ticket where issue like '%C%a';

select*from ticket where issue not like 'C%';

select*from ticket where issue like '%a';

select*from ticket where issue not like '%C%';

select*from ticket where issue like 'C____ ';
select*from ticket where issue like '____ _____ __b';
select*from ticket where issue like '__o__';
select*from ticket where issue not like 's____';

select*from ticket order by issue;

select*from ticket order by issue asc,raised_on asc;
select * from ticket order by raised_on asc;

select*from ticket order by issue, raised_on;

select*from ticket order by raised_on asc, issue asc;




