# Write your MySQL query statement below
with logins as (
    select player_id,event_date,
    lag(event_date) over (partition by player_id order by event_date)as prev_date,
    lead(event_date) over (partition by player_id order by event_date)as next_date
    from Activity
)
select round(
    sum(case when datediff(next_date,event_date)=1 then 1 else 0 end)/count(*),2) as fraction
from logins
where prev_date is null


