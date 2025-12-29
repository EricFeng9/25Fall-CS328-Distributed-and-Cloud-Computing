# CS328 - Distributed Systems and Cloud Computing - Assignment 2

**November 11, 2025**

**Junming Feng - 12311031**

---

## 1. Introduction

This project aims to design and implement a microservices-based online SUSTech Merch Store. The system receives client requests through an exposed RESTful API service and uses internal gRPC microservices for database operations and logging, ultimately creating a fully functional, scalable, and highly available distributed application.

The core technology stack includes:
- **API Gateway/Business Logic**: Python (FastAPI)
- **Internal Inter-service Communication**: gRPC (using Protocol Buffers to define services)
- **!Bonus1 - Database Service**: Go
- **Logging Service**: Python
- **Database**: PostgreSQL
- **Message Queue**: Apache Kafka
- **Containerization & Orchestration**: Docker & Docker Compose
- **!Bonus2 - Load Balancing**: NGINX

---

## 2. Architecture Design and Implementation Details

### 2.1 Overall Architecture

The system follows a classic microservice design pattern, as shown in the figure below. All requests from external clients (users, administrators) first reach the **API Service**. This service acts as the system's entry point and gateway, responsible for handling RESTful requests, user authentication, and business logic. For operations requiring data persistence, the API Service calls the backend **DB Service** via gRPC. Concurrently, for centralized monitoring and auditing, the API Service streams all operation logs to the **Logging Service** via gRPC, which then publishes the log messages to a **Kafka Topic**. All services run within the same Docker Compose network, achieving environment isolation and service discovery.

![Architecture Diagram](./figure/architecture.jpg)

### 2.2 API Service

The API Service is the core business logic layer of the system, built with the **FastAPI** framework.

- **Main Responsibilities**:
  1.  Provide a RESTful API interface compliant with the **OpenAPI v3** specification for external clients.
  2.  Handle user registration and login, using **JSON Web Token (JWT)** for stateless authentication.
  3.  Act as a gRPC client to call the DB Service and Logging Service to complete specific tasks.
  4.  Use **Pydantic** models for data validation and serialization.

- **JWT Authentication Implementation**:
  Implemented through FastAPI's dependency injection system. We define a `get_current_user` function as a dependency for routes that require authentication. This function extracts the token from the request header, decodes and validates it, and finally returns the corresponding user information. This allows protected routes to easily reuse the authentication logic.

  ```python
  # /src/api_service/main.py (partial code)

  # Define OAuth2 password Bearer flow
  oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

  async def get_current_user(token: str = Depends(oauth2_scheme)):
      # ... (Token decoding and validation logic)
      
      # Get user info from DB service
      user_response = await db_service_client.GetUserByUsername(
          db_pb2.GetUserByUsernameRequest(username=token_data.username)
      )
      # ... (Handle user not found case)
      return user_response.user
  ```

### 2.3 DB Service

The DB Service is the data persistence center of the system, responsible for all interactions with the PostgreSQL database.

- **Communication Protocol**: gRPC
- **Main Responsibilities**:
  1.  Provide atomic CRUD operations for the `products`, `users`, and `orders` tables.
  2.  Define the service contract through a **gRPC Proto file** (`db_service.proto`), including all RPC methods and message bodies.
  3.  Maintain an internal database **connection pool** to reuse database connections, reducing the overhead of frequently creating and destroying connections and improving performance.
  4.  Implement transaction processing. For example, when updating product stock, it uses `SELECT ... FOR UPDATE` to lock the row, ensuring atomicity and data consistency.

- **Service Definition Example** (`db_service.proto`):
  ```protobuf
  // /src/db_service_go/db/db_service.proto (partial code)

  service DatabaseService {
      // Product RPCs
      rpc GetProduct(GetProductRequest) returns (GetProductResponse);
      rpc ListProducts(ListProductsRequest) returns (ListProductsResponse);
      rpc UpdateProductStock(UpdateProductStockRequest) returns (UpdateProductStockResponse);

      // User RPCs
      rpc CreateUser(CreateUserRequest) returns (CreateUserResponse);
      // ... other user and order RPCs
  }
  ```

### 2.4 Logging Service

The Logging Service provides a centralized logging pipeline.

- **Communication Protocol**: gRPC (Client Streaming)
- **Main Responsibilities**:
  1.  Receive log message streams from the API Service.
  2.  Publish the received logs in real-time to the `log-channel` topic in Kafka.
  3.  Use the `confluent-kafka` library as the Kafka producer.

- **Client Streaming RPC**:
  The API Service establishes a persistent gRPC connection with the Logging Service upon startup. Through this connection, the API Service can continuously send log messages to the Logging Service at any time without initiating a new RPC call for each log. This pattern is ideal for high-frequency, low-latency log transmission scenarios.

---

## 3. Containerization and Service Orchestration

This project is fully based on **Docker** containerization technology and uses **Docker Compose** to define and run the multi-service application.

### 3.1 Dockerfile

Each service (`api_service`, `logging_service`, `db_service_go`, `nginx`) has its own `Dockerfile`.

- **Multi-stage build for Go service**: The `Dockerfile` for `db_service_go` uses a **multi-stage build** strategy.
  1.  **builder stage**: In a `golang:alpine` image with the full Go toolchain, install `protoc` and its Go plugins, generate gRPC code, download dependencies, and compile the final statically linked executable.
  2.  **final stage**: Start from a minimal `scratch` image and only copy the compiled executable from the `builder` stage.
  The advantage of this approach is that the final production image is extremely small (about 15MB), contains no source code, build tools, or unnecessary system libraries, greatly improving security and deployment efficiency.

- **Python services**: Use the standard `python:3.11-slim` image, install dependencies, copy source code, and generate gRPC code.

### 3.2 Docker Compose (`compose.yaml`)

The `compose.yaml` file is the "master conductor" of the entire project, defining all services, their dependencies, network configurations, volumes, and environment variables.
- **Service Definitions**: Defines core services like `postgres`, `zookeeper`, `kafka`, `db_service`, `logging_service`, `nginx`, `api_service`, and auxiliary services.
- **Networking**: All services run in a default bridge network and can access each other directly by service name (e.g., `db_service`), enabling service discovery.
- **Data Persistence**: A `volume` (`postgres_data`) is defined for PostgreSQL to ensure data is preserved even if the container is deleted and recreated.
- **Environment Variables**: Sensitive information (like database passwords) is decoupled from the `compose.yaml` configuration using an `.env` file, enhancing security.

---

## 4. Experiments and Validation

### 4.1 API Testing

End-to-end testing of the API service can be performed using tools like `cURL`. All requests should be sent to the port exposed by NGINX, `http://localhost:8000`. The following demonstrates a complete user lifecycle, covering all API endpoints required by this assignment.

#### 1. Register a New User (`POST /register`)
```bash
curl -X POST "http://localhost:8000/register" \
     -H "Content-Type: application/json" \
     -d '{
           "sid": "11111111",
           "username": "testuser",
           "email": "test@test.com",
           "password": "11111111"
         }'
```
*Response: Returns the newly created user information. Note the returned user ID, which is `5` here.*
![image](./figure/register_new.jpg)

#### 2. Log in to Get a Token (`POST /login`)
```bash
TOKEN=$(curl -s -X POST "http://localhost:8000/login" \
    -H "Content-Type: application/x-www-form-urlencoded" \
    -d "username=testuser&password=11111111" | jq -r .access_token)
echo $TOKEN
```
*Response: Returns a JWT Token.*

![image](./figure/get_token.jpg)

*Subsequent requests that require authentication will need this token. We store it in a shell variable for reuse.*

#### 3. Browse Products
- **Get all products (`GET /products`)**
```bash
curl -X GET "http://localhost:8000/products" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/all_product.jpg)

- **Get details of product with ID 1 (`GET /products/{product_id}`)**
```bash
curl -X GET "http://localhost:8000/products/1" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/1_product.jpg)

#### 4. Manage Orders
- **Place an order: Buy 2 units of product with ID 1 (`POST /orders`)**
```bash
curl -X POST "http://localhost:8000/orders" \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer $TOKEN" \
     -d '{
           "product_id": 1,
           "quantity": 2
         }'
```
![image](./figure/2_1_product.png)
`{"id":3,"user_id":5,"product_id":1,"quantity":2,"total_price":99.98,"created_at":"2025-11-11T14:18:09Z"}`

*Response: Returns the newly created order information. Note the returned order ID, which is `3` here.*


- **Query all orders for a user (`GET /users/{user_id}/orders`)**
```bash
curl -X GET "http://localhost:8000/users/$USER_ID/orders" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/all_orders.png)

- **Query details of a specific order (`GET /orders/{order_id}`)**
```bash
curl -X GET "http://localhost:8000/orders/$ORDER_ID" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/spe_order.png)

- **Cancel an order (`DELETE /orders/{order_id}`)**
```bash
curl -X DELETE "http://localhost:8000/orders/$ORDER_ID" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/del_order.png)
*Response: HTTP 204 No Content, indicating successful deletion.*

#### 5. Manage User Information
- **Get current user details (`GET /users/{user_id}`)**
```bash
curl -X GET "http://localhost:8000/users/$USER_ID" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/get_user_info.png)

- **Update user information (change email) (`PUT /users/{user_id}`)**
```bash
curl -X PUT "http://localhost:8000/users/$USER_ID" \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer $TOKEN" \
     -d '{
           "email": "new_email@test.com"
         }'
```
![image](./figure/update_user_info.png)


- **Delete account (`DELETE /users/{user_id}`)**
```bash
curl -X DELETE "http://localhost:8000/users/$USER_ID" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/del_user_info.png)
*Response: HTTP 204 No Content, indicating successful deletion.*

### 4.2 Log Monitoring

You can monitor the log messages pushed by the Logging Service in real-time by entering the Kafka container and using its built-in consumer script.

```bash
# Execute in another terminal
docker compose exec kafka kafka-console-consumer.sh \
    --bootstrap-server localhost:9092 \
    --topic log-channel \
    --from-beginning
```
When you perform operations on the API, you should see corresponding JSON-formatted log output in this terminal.

---

## 5. Bonus Implementation

### 5.1 Bonus 1: Cross-language gRPC

This project successfully implements communication between a Python gRPC client (`api_service`) and a Go gRPC server (`db_service_go`).
- **Implementation Process**:
  1.  Completely rewrote all gRPC methods of the DB Service in Go.
  2.  Used the `jackc/pgx/v5` library and its `pgxpool` for a high-performance PostgreSQL connection pool.
  3.  Created a new `db_service_go/Dockerfile` using a multi-stage build to generate a minimal `scratch` image.
  4.  In `compose.yaml`, switched the `build` context for `db_service` from the original Python directory to the Go directory.
- **Core Advantage**:
  This process fully demonstrates one of the biggest advantages of gRPC and Protocol Buffers: **language independence**. Because the service contract is strictly defined by the `.proto` file, we can seamlessly replace the server-side implementation language without **any changes** to the client-side code.

### 5.2 Bonus 2: NGINX Load Balancing

- **Implementation Process**:
  1.  Created the `src/nginx/nginx.conf` configuration file. It defines an `upstream api_backend` service pool and uses the `proxy_pass` directive to forward all requests to this pool.
  2.  Created `src/nginx/Dockerfile`, which copies the above configuration file into the official `nginx:alpine` image.
  3.  Modified `compose.yaml`:
     -   Added a new `nginx` service, mapping the host's port `8000` to the NGINX container's port `80`.
     -   **Removed** the `ports` mapping and fixed `container_name` for `api_service`.
     -   Added `deploy: replicas: 3` configuration for `api_service` and started 3 replicas using the command `docker compose up --scale api_service=3`.
- **Verification**:
  After starting the services, observe the output of `docker compose logs`. When calling `curl http://localhost:8000/` multiple times, you can see that the logs are alternately printed by the three different container instances: `assign2-api_service-1`, `assign2-api_service-2`, and `assign2-api_service-3`. This proves that NGINX successfully distributed the requests in a round-robin fashion to the multiple API service replicas, achieving load balancing.

![image](./figure/api1.png)
![image](./figure/api2.png)
![image](./figure/api3.png)
![image](./figure/nginx.png)

---

## 6. Conclusion

This project successfully built and deployed a fully functional distributed microservice application. Through this process, we practiced core concepts of distributed systems such as RESTful API design, gRPC inter-service communication, service containerization, and multi-service orchestration.

---

## 7. How to Run

1.  **Prepare Environment Variables**:
    Copy `.env_example` to create an `.env` file and modify the values as needed.
    ```bash
    cp .env_example .env
    ```

2.  **Build and Start All Services**:
    Use the following command to start the entire application, including 3 replicas of the API service.
    ```bash
    docker compose up --build --scale api_service=3
    ```

3.  **Access Services**:
    -   **API Entry Point**: `http://localhost:8000`
    -   **API Debugging**: `http://localhost:8000/docs`

4.  **Stop and Clean Up**:
    ```bash
    docker compose down -v
    ```
