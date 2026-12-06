### Useful Commands on Ubuntu

* **Start services and build Python image:**
```bash
docker compose up -d --build

```


* **Run your Python practice script inside the service network:**
```bash
docker compose exec app python main.py

```


* **Open an interactive shell inside `app`:**
```bash
docker compose exec app bash

```


* **Inspect logs or tear down (keep volumes):**
```bash
docker compose logs -f
docker compose down

```


* **Reset databases completely (deletes named volumes):**
```bash
docker compose down -v

```



### Tips for Service Programming Practice

* **Use service names as hosts:** Inside `app`, connect to `mysql` and `redis` (not `localhost`), because each container has its own network namespace on `backend_net`.
* **Port conflicts on Ubuntu:** If port `3306` or `6379` is already used by a host service, change the left-hand host port mapping (for example `"13306:3306"` or `"16379:6379"`) while keeping container-to-container traffic on `3306` and `6379`.
