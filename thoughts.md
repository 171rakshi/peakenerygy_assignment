# THOUGHTS.md

1. How do you prevent duplicate readings?

I prevent duplicate readings by enforcing a database-level unique constraint on the
combination of device and timestamp. This ensures data integrity even if the import
process is run multiple times. At the application level, I use get_or_create during
bulk ingestion to avoid inserting duplicate records.



2. How does your code fetch the latest reading per device?

The latest reading is fetched by ordering the readings by timestamp in descending
order for each device and selecting the first entry. This approach reliably returns
the most recent reading regardless of insertion order.


3. What happens if readings are inserted out of order?

Out-of-order inserts do not impact the system because all queries are timestamp-based.
The latest reading and summaries are always calculated using the timestamp field,
not the order in which records were inserted.


4. What part of your solution would break first at large scale?

At scale, database queries performing aggregations over large volumes of time-series
data would become the first bottleneck. Without caching, indexing optimizations, or
data partitioning, summary endpoints would experience performance degradation.


5. What is the best way to handle time-series data?

For large-scale systems, I would add indexes on device and timestamp fields or use a
time-series optimized database. Partitioning data by time ranges would also help
improve query performance and storage efficiency.


6. If this Django project were deployed using Docker, which components would you place in separate containers and why?

I would separate the Django application, database, and background workers into
individual containers. This separation allows independent scaling, better fault
isolation, and easier maintenance.



7. Why is Django’s runserver not suitable for production usage?

Django’s runserver is intended only for development. It is not designed for handling
high traffic, lacks security hardening, and does not support efficient concurrency.
In production, a WSGI server such as Gunicorn or uWSGI should be used.



8. How would you manage environment variables in a Docker-based deployment?

Environment variables would be managed using Docker environment files or deployment
secrets and accessed within Django using `os.environ`. This prevents sensitive
configuration from being hardcoded in the codebase.



9. What problems does Docker solve compared to running Django directly on a virtual machine?

Docker ensures consistent environments across development and production, simplifies
dependency management, and enables faster, more reliable deployments compared to
traditional VM-based setups.



10. Which part of this system would you scale first under increased load, and why?

I would scale the API layer handling read-heavy endpoints first, since device listings
and summary APIs are accessed more frequently than data ingestion operations.



11. What kind of tasks in this project would be suitable to run using Celery, and why?

Tasks such as bulk CSV imports, periodic cleanup of old readings, and report generation
are suitable for Celery because they are time-consuming and should not block API
responses.



12. Which tasks should NOT be handled by Celery?

Tasks that require immediate responses, such as input validation and basic CRUD
operations, should remain inside Django views to keep latency low.



13. What happens if a Celery task fails halfway through execution?

If a Celery task fails, it can be retried automatically based on retry policies. If
retries are exhausted, the task is marked as failed and can be inspected using logs
or monitoring tools.



14. Where would task results or progress be stored, if needed?

Task results or progress can be stored in a result backend such as Redis or a database,
depending on the level of tracking required.


15. How does Celery improve scalability compared to running everything inside Django views?

Celery offloads long-running tasks from the request-response cycle, keeping the Django
application responsive and allowing background processing to scale independently.
