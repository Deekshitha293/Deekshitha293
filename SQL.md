# Seven days of SQL

Use SQLite 3.39+ and the sample KD Decors bookings below. All records are fictional. Spend 30 minutes studying, 60 writing queries, 20 checking edge cases and 10 saving your solutions.

[Edit this checklist](https://github.com/Deekshitha293/Deekshitha293/edit/main/SQL.md). Change one `[ ]` to `[x]` after finishing a day and commit to main.

- [ ] Day 1 · Filtering and sorting
- [ ] Day 2 · Aggregation
- [ ] Day 3 · Joins
- [ ] Day 4 · Subqueries and CASE
- [ ] Day 5 · CTEs and windows
- [ ] Day 6 · Indexes and transactions
- [ ] Day 7 · Booking report and interview review

## Practice database

Run once in a fresh SQLite database. Amounts are in rupees.

```sql
CREATE TABLE clients(id INTEGER PRIMARY KEY, name TEXT, city TEXT);
CREATE TABLE bookings(id INTEGER PRIMARY KEY, client_id INTEGER REFERENCES clients(id), day TEXT, kind TEXT, amount INTEGER, status TEXT);
INSERT INTO clients VALUES (1,'Mira','Bengaluru'),(2,'Ali','Mysuru'),(3,'Dev','Bengaluru'),(4,'Anu','Pune');
INSERT INTO bookings VALUES
(1,1,'2026-01-02','Wedding',30000,'paid'),
(2,2,'2026-01-12','Birthday',8000,'paid'),
(3,1,'2026-02-01','Birthday',8000,'paid'),
(4,3,'2026-02-02','Wedding',40000,'pending'),
(5,2,'2026-02-02','Wedding',25000,'cancelled'),
(6,1,'2026-03-04','Launch',15000,'paid'),
(7,2,'2026-03-05','Launch',12000,'paid');
```

Write one query per prompt. For revenue, count only paid bookings.

### Day 1
List client names, distinct cities, unique event types, paid bookings, unpaid active bookings, February events, bookings above ₹10k, birthdays, the three highest quotes and the latest booking.

### Day 2
Find total bookings, revenue, average paid amount, smallest quote, largest quote, counts by status, revenue by kind, revenue by month, customers with multiple paid bookings and kinds earning over ₹20k.

### Day 3
Join names to bookings. Show paid events with cities. Include clients without events using LEFT JOIN and repeat with RIGHT JOIN. Find clients with no bookings, revenue by city, spend per client including zero, same-city client pairs, pairs of events on one date and repeat customers by name.

### Day 4
Find above-average quotes, the largest paid booking, clients with pending events using EXISTS, clients without paid events using NOT EXISTS and bookings above their category average. Use CASE to label price bands, separate paid and pending sums and flag cancellations.

### Day 5
Use CTEs for monthly revenue and repeat buyers. Calculate running revenue, rank bookings by value, compare DENSE_RANK on ties, number events per client, find each client's previous event with LAG and calculate month-over-month revenue changes. Break date ties with id.

### Day 6
Inspect a client/date lookup with EXPLAIN QUERY PLAN. Create an index on (client_id, day). Compare plans. Update a pending booking inside a transaction and roll it back. Sketch a normalized schema for multiple services per booking.

### Day 7
Build a report with monthly revenue, top client and pending value. Add one recommendation. Check your totals against ₹73,000 paid, ₹40,000 pending and ₹53,000 paid by Mira.

Interview review — explain WHERE vs HAVING, NULL comparisons, COUNT(*) vs COUNT(column), duplicate joins, LEFT vs INNER JOIN, EXISTS vs IN, CTEs, rank ties, composite index order and rollback.
