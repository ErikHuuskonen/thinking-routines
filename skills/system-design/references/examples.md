# Examples: system-design

Weak → good pairs for the criteria most often missed. Invented for this routine, outside the source's own examples.

## Every component has a reason

- **Weak:** "A room-booking service for a 300-person office: API gateway → booking microservice → Kafka → notification
  microservice → Cassandra."
- **Good:** "Estimated load: ~2 bookings a minute, 300 users. One web app with a relational database covers it; e-mail
  notifications go through a background job table, not a queue service. Revisit if a second building joins."
- **Why:** the weak design adds a queue and a wide-column store that no use case or number needs.

## Estimates show their arithmetic and peak

- **Weak:** "Traffic is moderate, a few thousand requests."
- **Good:** "50,000 users × 4 checks a day = 200,000 requests/day ≈ 2.3 requests/s average (÷ 86,400).
  Assumed peak at 9:00: 10× → ~25 requests/s."
- **Why:** the weak one cannot be checked, has no rate, and no peak.

## Scaling follows the read:write ratio

- **Weak:** "Delivery vans send a GPS point every 5 s; add a Redis cache in front of the database to scale."
- **Good:** "2,000 vans × 1 point / 5 s = 400 writes/s, reads are a few dashboard views: write-heavy. Batch points into
  one insert per van per minute and partition the table by day; a cache would not touch the bottleneck."
- **Why:** a cache relieves reads; the bottleneck here is writes.

## Every scaling change names its cost

- **Weak:** "Add read replicas."
- **Good:** "Add two read replicas for the report queries (reads at peak ~300/s vs ~120/s per node). Cost: reports may
  lag the primary by seconds; acceptable, since reports are daily."
- **Why:** the weak one hides the consistency trade-off and the number that justified it.
