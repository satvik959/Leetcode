# Write your MySQL query statement below
select p.product_name as product_name,sum(o.unit) as unit 
from Products p
left join Orders o on p.product_id=o.product_id
where o.order_date>='2020-02-01' and o.order_date<='2020-02-29'
group by p.product_name
having sum(unit)>99
