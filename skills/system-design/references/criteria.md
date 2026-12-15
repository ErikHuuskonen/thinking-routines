# Criteria: system-design

What a finished design must satisfy, in our own words. Read before step 1; step 8 judges the design against it.
Each item: an observable check · explicit (location in source) or inferred (reason).
Source: System Design Primer (see SOURCE.md); "approach" = its section on approaching a design question,
"example" = its worked URL-shortener / paste-service solution, "appendix" = its estimation tables.

## Step 1–2: Scope

### Criteria
- Every use case names an actor and an action; the out-of-scope list is explicit · explicit (approach, step 1; example, step 1)
- Every quality target is measurable or marked as an assumption to confirm · inferred (the approach asks for constraints; unmeasurable ones cannot be checked in step 8)

### Anti-patterns
- Designing before scoping → spot it by: components appear before any use case or number

## Step 3: Estimates

### Criteria
- Average and peak rates, read:write ratio and data growth over a stated period are all present · explicit (approach, step 1 questions; example, "calculate usage")
- Each figure shows its arithmetic; assumed inputs are marked · inferred (estimates are only useful if they can be checked and updated)

### Rules of thumb
- ~2.5 million seconds per month; 1 request/s ≈ 2.5 million requests/month · explicit (example, conversion guide)
- Memory is roughly 4× faster than SSD and over 100× faster than spinning disk for sequential reads · explicit (appendix, latency table)

## Step 4: Architecture

### Criteria
- Every use case is traced through named components from client to storage and back · explicit (approach, step 2; example, step 3 per use case)
- Every component has a stated reason; none is there "because large systems have one" · explicit (approach, step 2: justify your ideas)

### Anti-patterns
- Buzzword architecture → spot it by: a component (queue, cache, microservice, NoSQL) with no use case or number that needs it

## Step 5: Core components

### Criteria
- Each core component has a data model or schema, an interface, and its key mechanism (e.g. how IDs are generated and collisions handled) · explicit (approach, step 3)
- The most frequent query is served by a key or index, not a scan · explicit (example, step 3 on indexes)
- At least one rejected alternative per core component, with the reason (e.g. relational vs key-value store) · explicit (example, step 3; approach, step 4: everything is a trade-off)

## Steps 6–7: Scaling

### Criteria
- The design is scaled from the initial version one bottleneck at a time, not replaced by a final architecture · explicit (example, step 4)
- Every added scaling component names the bottleneck and the load figure it addresses · explicit (example, step 4)
- Every scaling change states its cost or what it makes worse (consistency, complexity, money, latency) · explicit (approach, step 4)
- The scaling direction follows the read:write ratio: caching and read replicas for read-heavy load; batching, queues and partitioning for write-heavy load · inferred (the example is read-heavy; a write-heavy test in step 11 of add-routine needed the second half)

### Rules of thumb
- Serve popular or spiky reads from an in-memory cache before adding database capacity · explicit (example, step 4)
- Before partitioning a database, check whether one primary with replicas already covers the write rate · explicit (example, step 4)
- Monitoring and load testing are part of the design: scaling continues after launch · explicit (example, "ongoing")

### Anti-patterns
- Jumping to the final design → spot it by: sharding, multi-region or microservices at a load the estimates show one server handles
- Scaling off the hot path → spot it by: capacity added to a component no bottleneck in step 6 named
