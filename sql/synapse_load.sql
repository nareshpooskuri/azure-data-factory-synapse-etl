-- Azure Synapse dedicated SQL pool: staging + COPY INTO + transform
CREATE TABLE dbo.orders_staging (
    order_id INT, customer_id INT, order_date DATE,
    region NVARCHAR(50), amount DECIMAL(10,2)
)
WITH (DISTRIBUTION = ROUND_ROBIN, HEAP);

COPY INTO dbo.orders_staging
FROM 'https://<storage-account>.dfs.core.windows.net/raw/orders.csv'
WITH (FILE_TYPE = 'CSV', FIRSTROW = 2, CREDENTIAL = (IDENTITY = 'Managed Identity'));

CREATE TABLE dbo.orders_curated
WITH (DISTRIBUTION = HASH(customer_id), CLUSTERED COLUMNSTORE INDEX)
AS
SELECT order_id, customer_id, order_date, region, amount
FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY order_date DESC) AS rn
    FROM dbo.orders_staging WHERE customer_id IS NOT NULL AND amount IS NOT NULL
) deduped WHERE rn = 1;
