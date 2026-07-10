# MySQL Database Normalization & Query Optimization Suite

An enterprise-ready relational schema optimized for high-throughput ecommerce analytics workloads using Third Normal Form (3NF) rules, database benchmarking practices, and indexing.

## Architecture Highlights
- **Third Normal Form (3NF Validation)**: Eradicated transactional mutations and row anomalies by decoupling customer baselines, physical items, core orders, and line-item records into dedicated tables.
- **Strict Data Integrity Constraints**: Enforced cascading references, programmatic uniqueness, and non-negative value boundaries directly into database engines.

## Performance Bottleneck Isolation (Case Study)
Unoptimized multi-layered analytical query joins across massive unindexed data tables triggers deep storage table sweeps. 

### Applied Optimizations
1. Added composite covered indexes `(order_id, product_id)` to speed up operational lookups.
2. Isolated structural constraints to drastically narrow query paths inside processing plans.

### Performance Impact Results
- **Initial Query Execution Profile**: Full table scans causing heavy disk reads.
- **Post-Optimization Profile**: Index-driven nested loop resolution, dropping query cost overhead.
-