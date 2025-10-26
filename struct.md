```mermaid
  flowchart TB

  %% Client entity
  subgraph Client["👤 Client"]
    client_app["Client (browser or mobile)"]
  end

  %% Order service (horizontal containers)
  subgraph OrderService["🟦 Order Service"]
    direction LR
    order1["order-1"]
    order2["order-2"]
    order3["order-3"]
  end

  %% Database application
  subgraph DBApp["🗄️ Database App"]
    db_instance["db (wrapper around Redis)"]
  end

  %% Consumer service (horizontal containers)
  subgraph ConsumerService["🟩 Consumer Service"]
    direction LR
    consumer1["consumer-1"]
    consumer2["consumer-2"]
    consumer3["consumer-3"]
  end

  %% Nginx reverse proxy serving multiple endpoints
  subgraph NginxProxy["🌀 Nginx Reverse Proxy"]
    nginx_orders["/orders:8000"]
    nginx_auth["/auth:3000"]
    nginx_db["/db:5000"]
  end

  %% Redis server
  subgraph RedisServer["🟥 Redis Server"]
    redis1["redis-server:6379"]
  end

  %% Kafka cluster
  subgraph KafkaCluster["🟧 Kafka Cluster"]
    kafka1["kafka-node:9092"]
  end

  %% Connections
  Client -->|HTTP request| NginxProxy
  nginx_orders -->|serve order requests| OrderService
  nginx_auth -->|serve auth requests| AuthService["🟪 Auth Service (create JWT tokens)"]
  nginx_db -->|serve db requests| DBApp
  DBApp -->|store values in db| RedisServer
  OrderService -->|send to Kafka| KafkaCluster
  KafkaCluster -->|consume orders| ConsumerService
  ConsumerService -->|send to db wrapper| DBApp
  AuthService -->|send to db wrapper| DBApp
```