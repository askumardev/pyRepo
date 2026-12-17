# 15. Networking and APIs

## Concepts

- HTTP requests and responses
- REST APIs and JSON
- Methods and status codes
- Authentication and API keys
- `requests`, WebSockets, and sockets
- Headers, parameters, pagination, and rate limits
- Timeouts and credential security

## Example

```python
import requests

response = requests.get("https://api.example.com/items", timeout=10)
response.raise_for_status()
print(response.json())
```

## Practice

- Call a public API
- Build a weather client
- Create an authenticated REST API
