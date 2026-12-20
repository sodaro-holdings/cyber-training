# Local practice lab

OWASP Juice Shop is an intentionally insecure web app made for practice. Use it for every active test: ZAP, Nikto, XSS and CORS.

```bash
docker compose up -d       # start: http://127.0.0.1:3100
docker compose down -v     # stop and remove
```

- It listens on `127.0.0.1` only. Do not change that to `0.0.0.0`.
- Do not expose it to the internet or to a shared network.
- Project: https://github.com/juice-shop/juice-shop
