Analyze the Apache-style access log at /app/access.log and write the summary to /app/report.json. The output must meet these success criteria:

1. /app/report.json is a valid JSON object containing exactly the keys "total_requests", "unique_ips", and "top_path".
2. "total_requests" is an integer equal to the number of non-empty request records in /app/access.log.
3. "unique_ips" is an integer equal to the number of distinct client IP addresses in the first whitespace-delimited field of the log records.
4. "top_path" is a string equal to the request path that occurs most frequently in the quoted HTTP request lines.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
