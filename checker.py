import httpx

url = "https://captus.cc"
response  = httpx.get(url)
print(response.status_code)
print(response.elapsed.total_seconds())