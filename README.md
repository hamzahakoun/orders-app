
## Purpose of this App

A simple app where users can register orders to be processed. The app decouples order processing from registration, allowing efficient asynchronous processing and high throughput. I tried to demonstrate many aspects of app creation and deployment, as well as provide a demo of the microservices architecture (mentioned in the `Concepts Covered in This App` section of this guide)

## Prerequisites

Docker + Docker Compose

## Application Structure

The app consists of the following components:

- **Orders Service**: An application to receive orders and push them to a Kafka cluster.  
- **Consumers**: Read orders from the Kafka cluster and store them in the database.  
- **Auth Service**: Generates JWT tokens and stores them in the database.  
- **Nginx Server**: Serves as a load balancer and reverse proxy, routing traffic between the three apps (Orders, Auth, and DB).  
- **Redis Server**: Serves as a database.  
- **Kafka Cluster**: Handles orders asynchronously by decoupling order registration and storage


## Concepts Covered in This App

1. **Python + FastAPI**
2. **GitHub Actions**
3. **Microservices (Demo)**: Multiple Docker containers managed using Docker Compose.  
4. **Auth + Middlewares**: JWT-based authentication and middleware implementation.  
5. **Unit Testing**
6. **Docker + Docker Compose**
7. **Logging**

## Disclaimer

Since this app is intended for **demo purposes**:

1. It uses **Redis** instead of a full-fledged database.  
2. Secrets are handled as **environment variables** (use more secure methods in production).  
3. The Kafka cluster consists of only one broker, serving both the controller and broker roles, and it does not require authentication or support SSL.


## How to Run

1. Navigate to the root directory (where the `docker-compose.yml` file is located).  
2. If you have `make` installed on your host, run `make run` otherwise, run `docker compose up -d` 
3. Wait until all images have been pulled and all containers are running.
4. Read the `How to play around the App` section
5. You can trigger tests by running `uv run pytest` in root directory (you need to install uv on your host), tests will be triggered automatically on each push to the `main` branch


## How to play around the App

Inside the `http.sh` file, you will find several `curl` requests.  
Replace the placeholders enclosed in `< >` with actual values and run the requests to interact with the app.


## Notes

1. There is a **visual representation** of the structure available. See `struct.md`.
2. You will find a log of all registered orders with timestamps in the `logs/orders.log` file on your host. It serves as proof that the order/worker cycle works correctly, since the worker and order apps are separate and communicate through a Kafka cluster: the order app pushes orders to Kafka, and the worker app reads from it and writes to the log file.
3. You can interact with the db service in the browser, open `http://localhost/db/<endpoint>` (samples in `http.sh`)