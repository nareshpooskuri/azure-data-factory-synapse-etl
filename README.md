# Azure Data Factory + Synapse ETL Pipeline

> Portfolio project by Naresh Pooskuri, Data Engineer. Built with sample data to demonstrate production-style data engineering patterns.

## Problem

Order files in ADLS Gen2 need to be loaded into Azure Synapse for reporting, with duplicates and null keys removed.

## Solution

An Azure Data Factory pipeline copies orders into a Synapse staging table (`COPY INTO`), then a transform deduplicates and writes a curated columnstore table distributed by customer. A local Python equivalent supports testing.

## Architecture

```mermaid
flowchart LR
    A[ADLS Gen2 orders.csv] --> B[Azure Data Factory Copy]
    B --> C[Synapse staging]
    C --> D[Transform / dedup]
    D --> E[Synapse curated]
```

## Tech Stack

Azure Data Factory, Azure Synapse, ADLS Gen2, T-SQL, Python

## How to Run

```bash
python src/transform.py
pytest
# Deploy adf/pipeline.json in Azure Data Factory, then run sql/synapse_load.sql in Synapse
```

## Sample Output

```text
Wrote 3 curated orders
```

## Author

Naresh Pooskuri — Data Engineer

- GitHub: https://github.com/nareshpooskuri
- LinkedIn: https://linkedin.com/in/naresh-pooskuri-202357200
