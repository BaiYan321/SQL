WITH cte AS (
    SELECT s.buyer_id, p.product_name
    FROM Sales AS s
    LEFT JOIN Product AS p
    ON s.product_id = p.product_id)

SELECT buyer_id
FROM cte
WHERE buyer_id IN (SELECT buyer_id FROM cte WHERE product_name = 'S8')
AND buyer_id NOT IN (SELECT buyer_id FROM cte WHERE product_name = 'iPhone')