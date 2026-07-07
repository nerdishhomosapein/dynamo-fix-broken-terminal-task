# Summarize an access log

An Apache-style access log is at `/app/access.log`. Each line looks like:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Parse the log and write a JSON summary to **`/app/report.json`** (a single JSON
object) with these three keys:

- `total_requests` (integer): the number of non-empty lines in the log (each
  line is one request).
- `unique_ips` (integer): the number of distinct client IP addresses (the first
  whitespace-separated field of each line).
- `top_path` (string): the request path (e.g. `/index.html`) that appears most
  often across all requests.

## Success criteria

1. The file `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the count of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
