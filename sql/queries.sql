-- Q1 Revenue by Plan
SELECT
    p.plan_name,
    ROUND(SUM(r.amount_inr), 2) AS total_revenue,
    ROUND(AVG(r.amount_inr), 2) AS avg_revenue,
    COUNT(DISTINCT s.subscriber_id) AS subscribers
FROM recharges r
JOIN subscribers s
    ON r.subscriber_id = s.subscriber_id
JOIN plans p
    ON s.plan_id = p.plan_id
WHERE r.status = 'success'
GROUP BY p.plan_name
ORDER BY total_revenue DESC;


-- Q2 Never Recharged Subscribers
SELECT
    s.subscriber_id,
    s.tenure_months
FROM subscribers s
LEFT JOIN recharges r
    ON s.subscriber_id = r.subscriber_id
    AND r.status = 'success'
WHERE r.subscriber_id IS NULL;

-- Q3 Ranking Within Cities
WITH revenue_per_subscriber AS (
    SELECT
        s.city,
        s.subscriber_id,
        SUM(r.amount_inr) AS total_revenue
    FROM subscribers s
    JOIN recharges r
        ON s.subscriber_id = r.subscriber_id
    WHERE r.status = 'success'
    GROUP BY s.city, s.subscriber_id
)

SELECT
    city,
    subscriber_id,
    total_revenue,

    RANK() OVER (
        PARTITION BY city
        ORDER BY total_revenue DESC
    ) AS rnk,

    DENSE_RANK() OVER (
        PARTITION BY city
        ORDER BY total_revenue DESC
    ) AS dense_rnk,

    ROW_NUMBER() OVER (
        PARTITION BY city
        ORDER BY total_revenue DESC,
        subscriber_id
    ) AS row_num

FROM revenue_per_subscriber;

-- Q4 Running Total for TP00010
SELECT
    recharge_date,
    amount_inr,

    SUM(amount_inr) OVER (
        ORDER BY recharge_date,
        recharge_id
    ) AS running_total

FROM recharges
WHERE subscriber_id = 'TP00010'
AND status = 'success';