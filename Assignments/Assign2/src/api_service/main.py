import grpc
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pydantic_settings import BaseSettings
import auth
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated
from fastapi import Response
from datetime import datetime
from fastapi import Depends, Form, HTTPException
from pydantic import BaseModel
from typing import Annotated, Optional
# 导入gRPC 代码
import db_service_pb2
import db_service_pb2_grpc
import logging_service_pb2
import logging_service_pb2_grpc

#通过openapi_url参数让FastAPI读取openapi.yaml
#FastAPI会根据设计自动生成交互式文档
app = FastAPI(
    title="SUSTech Merch Store API",
    description="API for SUSTech Merch Store",
    version="1.0.0",
    openapi_url="/openapi.json", 
    docs_url="/docs",           
    redoc_url="/redoc"           
)

#配置管理
class Settings(BaseSettings):
    """
    使用Pydantic的BaseSettings管理配置
    """
    db_service_url: str = "localhost:50051"
    logging_service_url: str = "localhost:50052"

#创建一个全局的settings实例
settings = Settings()

#---GRPC客户端Stub
db_channel = None
db_stub = None
logging_channel = None
logging_stub = None

@app.on_event("startup")
async def startup_event():
    """
    FastAPI 应用启动时执行的事件。
    在这里创建到GRPC/服务器的连接。
    """
    global db_channel, db_stub, logging_channel, logging_stub
    #创建到DB Service的channel
    #grpc.insecure_channel表示使用不加密的连接
    print(f"Connecting to DB Service at {settings.db_service_url}...")
    db_channel = grpc.insecure_channel(settings.db_service_url)
    #基于 channel 创建一个客户端stub
    db_stub = db_service_pb2_grpc.DatabaseServiceStub(db_channel)
    print("Connected to DB Service.")
    
    #创建到Logging Service的channel
    print(f"Connecting to Logging Service at {settings.logging_service_url}...")
    logging_channel = grpc.insecure_channel(settings.logging_service_url)
    #基于 channel 创建客户端stub
    logging_stub = logging_service_pb2_grpc.LoggingServiceStub(logging_channel)
    print("Connected to Logging Service.")

@app.on_event("shutdown")
async def shutdown_event():
    """
    关闭 gRPC 连接。
    """
    global db_channel, logging_channel
     # 关闭到 DB和logging的channel
    if db_channel:
        db_channel.close()
        print("🔌 Disconnected from DB Service.")

    if logging_channel:
        logging_channel.close()
        print("🔌 Disconnected from Logging Service.")
        
#---Pydantic模型

class Product(BaseModel):
    id: int
    name: str
    description: str | None = None 
    category: str | None = None
    price: float
    slogan: str | None = None
    stock: int
    
class UserRegister(BaseModel):
    sid: str
    username: str
    email: str
    password: str
    
class UserLogin(BaseModel):
    username: str
    password: str
    
class User(BaseModel):
    id: int
    sid: str
    username: str
    email: str
    
class UserUpdate(BaseModel):
    email: str | None = None
    password: str | None = None

class Order(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int
    total_price: float
    created_at: datetime

class OrderCreate(BaseModel):
    product_id: int
    quantity: int
#---API端口实现

@app.get("/", summary="欢迎接口")
def read_root():
    """
    返回一个欢迎消息。
    这是最简单的 GET 请求实现。
    """
    return {"message": "Welcome to the SUSTech Merch Store!"}

@app.get("/products", response_model=list[Product], summary="获取所有商品列表")
def list_products():
    """
    调用 DB Service 的 ListProducts RPC 获取所有商品的列表。
    """
    try:
        #grpc请求
        request = db_service_pb2.ListProductsRequest()
        #调用grpc服务
        response = db_stub.ListProducts(request)
        #检查调用结果
        if not response.success:
            # 如果 DB Service返回success=False就转换为一个 HTTP 异常
            raise HTTPException(status_code=503, detail=f"DB Service Error: {response.error_message}")
        #转换并返回数据
        products_list = [
            {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "category": p.category,
                "price": p.price,
                "slogan": p.slogan,
                "stock": p.stock,
            }
            for p in response.products
        ]
        return products_list

    except grpc.RpcError as e:
        #如果连接有问题
        print(f"gRPC Error while calling ListProducts: {e}")
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")

@app.get("/products/{product_id}", response_model=Product, summary="根据ID获取单个商品")
def get_product(product_id: int):
    """
    根据商品 ID 获取信息。
    
    参数:
        product_id (int): 商品 ID。
    """
    try:
        request = db_service_pb2.GetProductRequest(id=product_id)
        response = db_stub.GetProduct(request)
        
        if not response.success:
            raise HTTPException(status_code=404, detail=response.error_message)
        
        #转换返回数据
        product_data = {
            "id": response.product.id,
            "name": response.product.name,
            "description": response.product.description,
            "category": response.product.category,
            "price": response.product.price,
            "slogan": response.product.slogan,
            "stock": response.product.stock,
        }
        return product_data
    except grpc.RpcError as e:
        print(f"gRPC Error while calling GetProduct: {e}")
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")

@app.post("/register", status_code=201, summary="用户注册")
def register_user(user: UserRegister):
    #哈希密码
    hashed_password = auth.get_password_hash(user.password)
    try:
        request = db_service_pb2.CreateUserRequest(
            sid=user.sid,
            username=user.username,
            email=user.email,
            password_hash=hashed_password  # !! 存储的是哈希后的密码
        )
        response = db_stub.CreateUser(request)
        if not response.success:
            # 如果创建失败 返回 HTTP 400
            raise HTTPException(status_code=400, detail=response.error_message)
        #返回成功相应
        return {
            "user_id": response.user_id,
            "message": "User registered successfully"
        }
    except grpc.RpcError as e:
        # 捕获 gRPC 连接错误
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")

#从请求的 Authorization头部提取Token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")#告诉 Swagger UI，获取 Token 的端点是 /login。
async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    """
    FastAPI的依赖项
    从请求头中提取Token
    解码并验证Token。
    根据token信息返回数据
    """
    #解码 Token
    token_data = auth.decode_access_token(token)
    #验证Token 
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if token_data is None:
        raise credentials_exception
    #从数据库获取用户
    try:
        user_request = db_service_pb2.GetUserByUsernameRequest(username=token_data.username)
        user_response = db_stub.GetUserByUsername(user_request)
        if not user_response.success:
            raise credentials_exception
        #获取到全部的用户信息
        return user_response.user
    except grpc.RpcError:
        raise HTTPException(status_code=503, detail="Failed to connect to DB Service")

async def get_login_data(
        form_data: Optional[UserLogin] = None,
        username: Optional[str] = Form(None),
        password: Optional[str] = Form(None)
    ):
        #如果JSON解析成功，就返回JSON数据。
        #如果JSON解析失败，但表单字段存在，就用表单数据创建一个 UserLogin 对象并返回。
        if form_data:
            return form_data
        if username is not None and password is not None:
            return UserLogin(username=username, password=password)
        raise HTTPException(status_code=400, detail="Please provide username and password either in JSON body or form data.")

@app.post("/login", summary="用户登录")
def login_for_access_token(form_data: UserLogin = Depends(get_login_data)):
    """
    登陆处理，成功后返回 JWT Access Token。
    支持 JSON body 和 x-www-form-urlencoded（为了让ui也可也访问）
    """
    try:
        #根据用户名获取用户信息
        user_request = db_service_pb2.GetUserByUsernameRequest(username=form_data.username)
        user_response = db_stub.GetUserByUsername(user_request)
        #检查用户是否存在
        if not user_response.success or not auth.verify_password(form_data.password, user_response.user.password_hash):
            raise HTTPException(
                status_code=401,
                detail="Incorrect username or password",
                headers={"WWW-Authenticate": "Bearer"}, # 这是 OAuth2/Bearer Token规范的一部分
            )
        #密码验证通过，创建一个JWT token
        access_token = auth.create_access_token(
            data={"sub": user_response.user.username}
        )#用用户名作为唯一标识
        #返回 Token
        return {"access_token": access_token, "token_type": "bearer"}
    except grpc.RpcError as e:
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")

@app.get("/users/{user_id}", response_model=User, summary="根据ID获取用户信息")
async def read_user(user_id: int, current_user: Annotated[db_service_pb2.User, Depends(get_current_user)]):
    #Annotated[参数类型，参数值]
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this user's information")
    #直接使用 current_user 对象来构建响应。
    return {
        "id": current_user.id,
        "sid": current_user.sid,
        "username": current_user.username,
        "email": current_user.email
    }

@app.put("/users/{user_id}", status_code=200, summary="更新用户信息")
async def update_user(
    user_id: int, 
    user_update: UserUpdate,
    current_user: Annotated[db_service_pb2.User, Depends(get_current_user)]
):
    """
    更新用户信息 (邮箱或密码)。
    """
    #确保用户只能更新自己的账户
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this user")
    #gRPC 请求
    update_request = db_service_pb2.UpdateUserRequest(id=user_id)
    #检查是否有 email 需要更新
    if user_update.email:
        update_request.email = user_update.email
    #检查是否有 password 需要更新
    if user_update.password:
        hashed_password = auth.get_password_hash(user_update.password) #这里要哈希
        update_request.password_hash = hashed_password
    if not user_update.email and not user_update.password:
        return {"message": "No fields to update"}
    try:
        response = db_stub.UpdateUser(update_request)
        if not response.success:
            raise HTTPException(status_code=500, detail=response.error_message)
        return {"message": "User updated successfully"}
        
    except grpc.RpcError as e:
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")



@app.delete("/users/{user_id}", status_code=204, summary="删除用户账户")
async def delete_user(
    user_id: int,
    current_user: Annotated[db_service_pb2.User, Depends(get_current_user)]
):
    """
    删除用户账户。
    """
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this user")
    
    try:
        request = db_service_pb2.DeleteUserRequest(id=user_id)
        response = db_stub.DeleteUser(request)
        if not response.success:
            raise HTTPException(status_code=404, detail=response.error_message)
            
        # 对于204 No Content则不返回任何东西
        return Response(status_code=204)
        
    except grpc.RpcError as e:
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")

@app.post("/orders", response_model=Order, status_code=201, summary="创建新订单")
async def create_order(
    order_create: OrderCreate,
    current_user: Annotated[db_service_pb2.User, Depends(get_current_user)]
):
    """
    为当前登录用户创建一个新订单。
    """
    try:
        #获取商品信息
        product_request = db_service_pb2.GetProductRequest(id=order_create.product_id)
        product_response = db_stub.GetProduct(product_request)
        if not product_response.success:
            raise HTTPException(status_code=404, detail="Product not found")
        
        product = product_response.product
        #检查库存
        if product.stock < order_create.quantity:
            raise HTTPException(status_code=400, detail="Insufficient stock")
        #计算总价
        total_price = product.price * order_create.quantity
        #创建库存
        order_request = db_service_pb2.CreateOrderRequest(
            user_id=current_user.id,
            product_id=order_create.product_id,
            quantity=order_create.quantity,
            total_price=total_price
        )
        order_response = db_stub.CreateOrder(order_request)
        
        if not order_response.success:
            raise HTTPException(status_code=500, detail=f"Failed to create order: {order_response.error_message}")
        #更新库存
        stock_update_request = db_service_pb2.UpdateProductStockRequest(
            id=order_create.product_id,
            stock_change=-order_create.quantity #减少库存
        )
        stock_update_response = db_stub.UpdateProductStock(stock_update_request)
        
        if not stock_update_response.success:
            print(f"CRITICAL ERROR: Order {order_response.order_id} created, but failed to update stock!")
            # 尽管库存更新失败，但订单已创建，我们仍然返回订单信息。
        
        #获取完整订单信息并返回
        get_order_request = db_service_pb2.GetOrderRequest(id=order_response.order_id)
        final_order_response = db_stub.GetOrder(get_order_request)
        if not final_order_response.success:
             raise HTTPException(status_code=500, detail="Failed to retrieve created order.")
        return final_order_response.order

    except grpc.RpcError as e:
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")

@app.get("/users/{user_id}/orders", response_model=list[Order], summary="获取用户的所有订单")
async def list_user_orders(
    user_id: int,
    current_user: Annotated[db_service_pb2.User, Depends(get_current_user)]
):
    """
    获取指定用户的所有订单。
    """

    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to view these orders")
        
    try:
        request = db_service_pb2.ListOrdersByUserRequest(user_id=user_id)
        response = db_stub.ListOrdersByUser(request)
        if not response.success:
            raise HTTPException(status_code=500, detail=response.error_message)
        # Pydantic和FastAPI会自动处理Protobuf到JSON的转换
        return response.orders

    except grpc.RpcError as e:
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")

@app.get("/orders/{order_id}", response_model=Order, summary="获取单个订单信息")
async def get_order(
    order_id: int,
    current_user: Annotated[db_service_pb2.User, Depends(get_current_user)]
):
    """
    获取单个订单的信息。
    """
    try:
        request = db_service_pb2.GetOrderRequest(id=order_id)
        response = db_stub.GetOrder(request)

        if not response.success:
            raise HTTPException(status_code=404, detail="Order not found")
        if response.order.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not authorized to view this order")
        return response.order

    except grpc.RpcError as e:
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")


@app.delete("/orders/{order_id}", status_code=204, summary="取消订单")
async def delete_order(
    order_id: int,
    current_user: Annotated[db_service_pb2.User, Depends(get_current_user)]
):
    """
    取消一个订单。
    """
    try:
        #获取订单信息
        get_request = db_service_pb2.GetOrderRequest(id=order_id)
        get_response = db_stub.GetOrder(get_request)

        if not get_response.success:
            raise HTTPException(status_code=404, detail="Order not found")

        order_to_delete = get_response.order

        if order_to_delete.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not authorized to delete this order")

        #删除订单
        delete_request = db_service_pb2.DeleteOrderRequest(id=order_id)
        delete_response = db_stub.DeleteOrder(delete_request)

        if not delete_response.success:
            # 理论上不应该发生 吧
            raise HTTPException(status_code=500, detail="Failed to delete order")
            
        #恢复库存
        stock_update_request = db_service_pb2.UpdateProductStockRequest(
            id=order_to_delete.product_id,
            stock_change=order_to_delete.quantity #恢复库存，所以是正数
        )
        db_stub.UpdateProductStock(stock_update_request)

        return Response(status_code=204)

    except grpc.RpcError as e:
        raise HTTPException(status_code=503, detail=f"Failed to connect to DB Service: {e.details()}")