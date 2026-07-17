# Access log report

Analyze `/app/access.log` and write the result to `/app/report.json`.

Success criteria:

1. `/app/report.json` is a valid JSON object containing exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is an integer equal to the number of non-empty request records in the access log.
3. `unique_ips` is an integer equal to the number of distinct client IP addresses in the access log.
4. `top_path` is a string containing the request path that occurs most often in the access log, across all HTTP methods.
