CREATE OR REPLACE VIEW monthly AS
WITH totals AS (
 SELECT date_trunc('month',event_date) AS month_start,
 sum(total_laid_off) AS reported_layoffs, count(*) AS events,
 count(total_laid_off) AS events_with_counts
 FROM cleaned WHERE event_date IS NOT NULL GROUP BY 1
)
SELECT *, sum(reported_layoffs) OVER (ORDER BY month_start ROWS UNBOUNDED PRECEDING) AS cumulative_reported_layoffs FROM totals;
CREATE OR REPLACE VIEW industry_summary AS
SELECT coalesce(industry,'Unknown') AS industry, sum(total_laid_off) AS reported_layoffs,
 count(*) AS events, count(total_laid_off) AS events_with_counts
FROM cleaned GROUP BY 1;
