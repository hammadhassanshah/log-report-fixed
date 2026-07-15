There is an Apache-style access log at /app/access.log. Parse it and write a JSON summary to /app/report.json.

The report must be a single JSON object with exactly these three keys, and no others:

- total_requests: integer. The number of non-empty request lines in the log.
- unique_ips: integer. The number of distinct client IP addresses (the first whitespace-separated field on each line).
- top_path: string. The request path that appears most often across all requests (the path taken from the request line, for example "/index.html").

Success criteria:

1. /app/report.json exists and contains a single valid JSON object with exactly the keys total_requests, unique_ips, and top_path.
2. total_requests equals the number of non-empty request lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in the log.
4. top_path equals the most frequently requested path in the log.
