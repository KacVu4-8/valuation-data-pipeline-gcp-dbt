WITH BranchMetrics AS (
    SELECT 
        b.branch_id AS branch_name,
        b.branch_type,
        COUNT(f.valuation_id) AS total_requests,
        SUM(f.revenue_vnd) AS total_revenue
    FROM gold.fact_valuation f
    JOIN gold.dim_branch b ON f.branch_sk = b.branch_sk
    GROUP BY b.branch_id, b.branch_type
),
RankedBranch AS (
    SELECT 
        *,
        -- Window Function: Xếp hạng
        DENSE_RANK() OVER (ORDER BY total_revenue DESC) AS revenue_rank,
        -- Window Function: % Tỷ trọng doanh thu
        total_revenue / SUM(total_revenue) OVER () * 100 AS revenue_pct,
        -- Window Function: Running Total cho phân tích Pareto
        SUM(total_revenue) OVER (ORDER BY total_revenue DESC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_revenue
    FROM BranchMetrics
)
SELECT 
    branch_name,
    total_requests,
    total_revenue,
    revenue_rank,
    ROUND(revenue_pct, 2) AS pct_contribution,
    ROUND(running_revenue / SUM(total_revenue) OVER () * 100, 2) AS pareto_cumulative_pct
FROM RankedBranch
ORDER BY revenue_rank;