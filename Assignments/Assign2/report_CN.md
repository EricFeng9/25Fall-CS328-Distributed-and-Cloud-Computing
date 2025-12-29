
# CS328 - 分布式与云计算 - Assignment 2

**2025年11月11日**

**Junming Feng - 12311031**

---

## 1. 引言

本项目旨在设计并实现一个基于微服务架构的在线南科大纪念品商店 (SUSTech Merch Store)。该系统通过一个对外暴露的 RESTful API 服务接收客户端请求，并通过内部的 gRPC 微服务进行数据库操作和日志记录，最终实现了一个功能完整、可扩展、高可用的分布式应用。

项目核心技术栈包括：
- **API 网关/业务逻辑**: Python (FastAPI)
- **内部服务间通信**: gRPC (使用 Protocol Buffers 定义服务)
- **！Bonus1 - 数据库服务**: Go  
- **日志服务**: Python
- **数据库**: PostgreSQL
- **消息队列**: Apache Kafka
- **容器化与编排**: Docker & Docker Compose
- **！Bonus2 -负载均衡**: NGINX

---

## 2. 架构设计与实现细节

### 2.1 整体架构

系统遵循经典的微服务设计模式，如下图所示。所有外部客户端（用户、管理员）的请求都首先到达 **API 服务**。该服务作为系统的入口和网关，负责处理 RESTful 请求、用户认证和业务逻辑。对于需要数据持久化的操作，API 服务通过 gRPC 调用后端的 **DB 服务**。同时，为了集中监控和审计，API 服务将所有操作日志通过 gRPC 流式传输到**日志服务**，后者再将日志消息发布到 **Kafka Topic** 中。所有服务均运行在同一个 Docker Compose 网络中，实现了环境隔离和服务发现。

![Architecture Diagram](./figure/architecture.jpg)

### 2.2 API 服务 (API Service)

API 服务是系统的核心业务逻辑层，使用 **FastAPI** 框架构建。

- **主要职责**:
  1.  提供符合 **OpenAPI v3** 规范的 RESTful API 接口，供外部客户端调用。
  2.  处理用户注册、登录，并使用 **JSON Web Token (JWT)** 进行无状态认证。
  3.  作为 gRPC 客户端，调用 DB 服务和 Logging 服务来完成具体的任务。
  4.  使用 **Pydantic** 模型进行数据验证和序列化。

- **JWT 认证实现**:
  通过 FastAPI 的依赖注入系统实现。我们定义了一个 `get_current_user` 函数作为需要认证的路由的依赖项。该函数从请求头中提取 Token，解码并验证其有效性，最后返回对应的用户信息。这使得需要保护的路由可以轻松地复用认证逻辑。

  ```python
  # /src/api_service/main.py (部分代码)
  
  # 定义 OAuth2 密码 Bearer 流程
  oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

  async def get_current_user(token: str = Depends(oauth2_scheme)):
      # ... (Token 解码与验证逻辑)
      
      # 从 DB 服务获取用户信息
      user_response = await db_service_client.GetUserByUsername(
          db_pb2.GetUserByUsernameRequest(username=token_data.username)
      )
      # ... (处理用户不存在的情况)
      return user_response.user
  ```

### 2.3 数据库服务 (DB Service)

DB 服务是系统的数据持久化中心，负责所有与 PostgreSQL 数据库的交互。

- **通信协议**: gRPC
- **主要职责**:
  1.  提供对 `products`, `users`, `orders` 三张表的原子性 CRUD 操作。
  2.  通过 **gRPC Proto 文件** (`db_service.proto`) 定义服务契约，包括所有 RPC 方法和消息体。
  3.  内部维护一个数据库**连接池**，复用数据库连接，减少了频繁创建和销毁连接带来的开销，提升了性能。
  4.  实现了事务处理，例如在更新商品库存时，使用 `SELECT ... FOR UPDATE` 锁定了行，确保了操作的原子性和数据一致性。

- **服务定义示例** (`db_service.proto`):
  ```protobuf
  // /src/db_service_go/db/db_service.proto (部分代码)
  
  service DatabaseService {
      // Product RPCs
      rpc GetProduct(GetProductRequest) returns (GetProductResponse);
      rpc ListProducts(ListProductsRequest) returns (ListProductsResponse);
      rpc UpdateProductStock(UpdateProductStockRequest) returns (UpdateProductStockResponse);

      // User RPCs
      rpc CreateUser(CreateUserRequest) returns (CreateUserResponse);
      // ... 其他用户和订单 RPCs
  }
  ```

### 2.4 日志服务 (Logging Service)

日志服务提供了一个集中的日志收集管道。

- **通信协议**: gRPC (客户端流式传输)
- **主要职责**:
  1.  接收来自 API 服务的日志消息流。
  2.  将接收到的日志实时地发布到 Kafka 的 `log-channel` 主题中。
  3.  使用 `confluent-kafka` 库作为 Kafka 生产者。

- **客户端流式 RPC**:
  API 服务在启动时与日志服务建立一个持久的 gRPC 连接。通过这个连接，API 服务可以随时、连续地向日志服务发送日志消息，而无需为每条日志都发起一次新的 RPC 调用。这种模式非常适合高频率、低延迟的日志传输场景。

---

## 3. 容器化与服务编排

本项目完全基于 **Docker** 容器化技术，并使用 **Docker Compose** 进行多服务应用的定义和运行。

### 3.1 Dockerfile

每个服务（`api_service`, `logging_service`, `db_service_go`, `nginx`）都有其独立的 `Dockerfile`。

- **Go 服务的多阶段构建**: `db_service_go` 的 `Dockerfile` 采用了**多阶段构建 (multi-stage build)** 策略。
  1.  **builder 阶段**: 在一个包含完整 Go 工具链的 `golang:alpine` 镜像中，安装 `protoc` 及其 Go 插件，生成 gRPC 代码，下载依赖，并编译出最终的静态链接可执行文件。
  2.  **final 阶段**: 从一个极简的 `scratch` 镜像开始，仅从 `builder` 阶段复制编译好的可执行文件。
  这种做法的优势是最终生成的生产镜像体积极小（仅约 15MB），不包含任何源代码、编译工具或不必要的系统库，极大地提高了安全性和部署效率。

- **Python 服务**: 使用标准的 `python:3.11-slim` 镜像，安装依赖，复制源代码，并生成 gRPC 代码。

### 3.2 Docker Compose (`compose.yaml`)

`compose.yaml` 文件是整个项目的“总指挥”，定义了所有服务、它们之间的依赖关系、网络配置、数据卷和环境变量。
- **服务定义**: 共定义了 `postgres`, `zookeeper`, `kafka`, `db_service`, `logging_service`, `nginx`, `api_service` 等核心服务以及辅助服务。
- **网络**: 所有服务都在一个默认的 bridge 网络中，可以通过服务名（如 `db_service`）直接互相访问，实现了服务发现。
- **数据持久化**: 为 PostgreSQL 定义了一个 `volume` (`postgres_data`)，确保即使在容器被删除重建后，数据库中的数据也能得以保留。
- **环境变量**: 通过 `.env` 文件将敏感信息（如数据库密码）与 `compose.yaml` 配置解耦，提高了安全性。

---

## 4. 实验与验证

### 4.1 API 测试

可以使用 `cURL` 等工具对 API 服务进行端到端测试。所有请求都应发送到 NGINX 暴露的端口 `http://localhost:8000`。下面演示了一个完整的用户生命周期，覆盖了本次作业要求的所有 API 端点。

#### 1. 注册新用户 (`POST /register`)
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
*响应：返回新创建的用户信息。记下返回的用户ID，此处为 `5`。*
![image](./figure/register_new.jpg)

#### 2. 登录获取 Token (`POST /login`)
```bash
TOKEN=$(curl -s -X POST "http://localhost:8000/login" \
    -H "Content-Type: application/x-www-form-urlencoded" \
    -d "username=testuser&password=11111111" | jq -r .access_token)
echo $TOKEN
```
*响应：返回 JWT Token。*

![image](./figure/get_token.jpg)

*后续需要认证的请求都需要使用此 Token。我们将其存入一个 Shell 变量以便复用。*

#### 3. 浏览商品
- **获取所有商品列表 (`GET /products`)**
```bash
curl -X GET "http://localhost:8000/products" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/all_product.jpg)

- **获取 ID 为 1 的商品详情 (`GET /products/{product_id}`)**
```bash
curl -X GET "http://localhost:8000/products/1" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/1_product.jpg)
#### 4. 管理订单
- **下单: 购买 2 个 ID 为 1 的商品 (`POST /orders`)**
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

*响应：返回新创建的订单信息。记下返回的订单ID，此处为 `3`。*


- **查询用户的所有订单 (`GET /users/{user_id}/orders`)**
```bash
curl -X GET "http://localhost:8000/users/$USER_ID/orders" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/all_orders.png)
- **查询特定订单的详情 (`GET /orders/{order_id}`)**
```bash
curl -X GET "http://localhost:8000/orders/$ORDER_ID" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/spe_order.png)

- **取消订单 (`DELETE /orders/{order_id}`)**
```bash
curl -X DELETE "http://localhost:8000/orders/$ORDER_ID" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/del_order.png)
*响应：HTTP 204 No Content，表示成功删除。*

#### 5. 管理用户信息
- **获取当前用户详情 (`GET /users/{user_id}`)**
```bash
curl -X GET "http://localhost:8000/users/$USER_ID" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/get_user_info.png)

- **更新用户信息 (修改邮箱) (`PUT /users/{user_id}`)**
```bash
curl -X PUT "http://localhost:8000/users/$USER_ID" \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer $TOKEN" \
     -d '{
           "email": "new_email@test.com"
         }'
```
![image](./figure/update_user_info.png)


- **注销账户 (`DELETE /users/{user_id}`)**
```bash
curl -X DELETE "http://localhost:8000/users/$USER_ID" -H "Authorization: Bearer $TOKEN"
```
![image](./figure/del_user_info.png)
*响应：HTTP 204 No Content，表示成功删除。*

### 4.2 日志监控

可以通过进入 Kafka 容器并使用其内置的消费者脚本来实时监控由 Logging Service 推送的日志消息。

```bash
# 在另一个终端执行
docker compose exec kafka kafka-console-consumer.sh \
    --bootstrap-server localhost:9092 \
    --topic log-channel \
    --from-beginning
```
当对 API 进行操作时，应该能在这个终端看到对应的 JSON 格式的日志输出。

---

## 5. Bonus 实现

### 5.1 Bonus 1: 跨语言 gRPC

本项目成功实现了 Python gRPC 客户端 (`api_service`) 与 Go gRPC 服务端 (`db_service_go`) 之间的通信。
- **实现过程**:
  1.  使用 Go 语言完全重写了 DB Service 的所有 gRPC 方法。
  2.  使用了 `jackc/pgx/v5` 库及其 `pgxpool` 来实现高性能的 PostgreSQL 连接池。
  3.  创建了新的 `db_service_go/Dockerfile`，采用多阶段构建生成一个极小的 `scratch` 镜像。
  4.  在 `compose.yaml` 中，将 `db_service` 的 `build` 上下文从原来的 Python 目录切换到了 Go 目录。
- **核心优势**:
  这个过程充分展示了 gRPC 和 Protocol Buffers 的最大优势之一：**语言无关性**。由于服务契约由 `.proto` 文件严格定义，我们可以无缝地替换服务端的实现语言，而客户端代码**无需任何修改**。

### 5.2 Bonus 2: NGINX 负载均衡

- **实现过程**:
  1.  创建了 `src/nginx/nginx.conf` 配置文件。其中定义了一个 `upstream api_backend` 服务池，并使用 `proxy_pass` 指令将所有请求转发给这个池。
  2.  创建了 `src/nginx/Dockerfile`，它将上述配置文件复制到官方的 `nginx:alpine` 镜像中。
  3.  修改了 `compose.yaml`:
     -   添加了新的 `nginx` 服务，并将主机的 `8000` 端口映射到 NGINX 容器的 `80` 端口。
     -   **移除了** `api_service` 的 `ports` 映射和固定的 `container_name`。
     -   为 `api_service` 添加了 `deploy: replicas: 3` 配置，并使用 `docker compose up --scale api_service=3` 命令启动了 3 个副本。
- **验证**:
  启动服务后，观察 `docker compose logs` 的输出。在多次调用 `curl http://localhost:8000/` 时，可以看到日志是由 `assign2-api_service-1`, `assign2-api_service-2`, `assign2-api_service-3` 这三个不同的容器实例交替打印的，证明 NGINX 成功地将请求轮询分发到了后端的多个 API 服务副本，实现了负载均衡。
![image](./figure/api1.png)
![image](./figure/api2.png)
![image](./figure/api3.png)
![image](./figure/nginx.png)
---

## 6. 结论

本项目成功地构建并部署了一个功能完善的分布式微服务应用。通过这个过程，我们实践了 RESTful API 设计、gRPC 服务间通信、服务容器化、多服务编排等分布式系统的核心概念。
---

## 7.如何运行

1.  **准备环境变量**:
    从 `.env_example` 复制创建 `.env` 文件，并根据需要修改其中的值。
    ```bash
    cp .env_example .env
    ```

2.  **构建并启动所有服务**:
    使用以下命令启动整个应用，包括 3 个 API 服务副本。
    ```bash
    docker compose up --build --scale api_service=3
    ```

3.  **访问服务**:
    -   **API 入口**: `http://localhost:8000`
    -   **API 调试**: `http://localhost:8000/docs`

4.  **停止并清理**:
    ```bash
    docker compose down -v
    ```
