import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
create table claims (claim text primary key, member text, service_day text);
create table coverage (member text, plan text, start_day text, end_day text);
insert into claims values ('C1','M1','2026-02-01'),('C2','M2','2026-02-01'),
                          ('C3','M3','2026-02-01');
insert into coverage values ('M1','old','2026-01-01','2026-02-01'),
 ('M1','new','2026-02-01',null),('M3','A','2026-01-01',null),
 ('M3','B','2026-01-15',null);
""")
rows = db.execute("""
select c.claim, case when count(v.plan)=1 then min(v.plan) end,
       case count(v.plan) when 0 then 'unmatched'
       when 1 then 'eligible' else 'ambiguous' end
from claims c left join coverage v
on c.member=v.member and c.service_day>=v.start_day
and (v.end_day is null or c.service_day<v.end_day)
group by c.claim order by c.claim
""").fetchall()
assert rows == [('C1','new','eligible'),('C2',None,'unmatched'),
                ('C3',None,'ambiguous')]
for row in rows:
    print(row)
