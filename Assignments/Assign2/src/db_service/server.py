from itertools import product
from math import prod
import os
from unicodedata import category
from warnings import catch_warnings
import grpc
from concurrent import futures
import psycopg2
from psycopg2 import pool
from datetime import datetime

import db_service_pb2
import db_service_pb2_grpc

class DatabaseService(db_service_pb2_grpc.DatabaseServiceServicer):
    """
    gRPc服务器
    使用连接池管理postgresql连接
    """
    
    def __init__(self):
        #从环境变量读取数据库配置
        self.db_pool = psycopg2.pool.SimpleConnectionPool(
            minconn = 1,
            maxconn =20,
            user=os.getenv('POSTGRES_USER','dncc'),
            password=os.getenv('POSTGRES_PASSWORD', 'dncc'),
            host=os.getenv('POSTGRES_HOST', 'postgres'),
            port=os.getenv('POSTGRES_PORT', '5432'),
            database=os.getenv('POSTGRES_DB', 'goodsstore')
        )
        print("Database Service connection pool created")
    
    def _get_connection(self):
        """
        从连接池获取连接
        """
        return self.db_pool.getconn()
    
    def _put_connection(self,conn):
        """
        归还连接到连接池
        """
        self.db_pool.putconn(conn)
    
    # Products ===========================
    
    def GetProduct(self,request,context):
        """
        获取单个商品信息
        requeres: GetProductRequest - 包含要查询的商品ID
        context:gRPC上下文对象 - 用于设置错误状态码
        
        return:
            GetProductResponse - 包含商品信息或错误信息
        """
        conn = None
        try:
            #从连接池获取一个数据库连接
            conn = self._get_connection()
            
            #使用with语句创建游标，自动管理游标生命周期
            with conn.cursor() as cursor:
                #执行sql查询
                cursor.execute(
                    "SELECT id, name, description, category, price, slogan, stock, created_at "
                    "FROM products WHERE id = %s",
                    (request.id,)
                )
                #获取查询结果
                row = cursor.fetchone()
                
                #检查是否找到商品
                if row:
                    #找到商品，构造product消息对象
                    product = db_service_pb2.Product(
                        id =row[0],
                        name=row[1],
                        description = row[2] or "",
                        category = row[3] or "",
                        price = float(row[4]),
                        slogan = row[5] or "",
                        stock = row[6],
                        created_at = row[7].isoformat() if row[7] else"" # 时间要转为ISO格式字符串
                    )
                    #返回成功相应，包含商品信息
                    return db_service_pb2.GetProductResponse(
                        success =True,
                        product = product
                    )
                else:
                    #未找到商品
                    return db_service_pb2.GetProductResponse(
                        success = False,
                        error_message = f"Product with id {request.id} not found"
                    )
        except Exception as e:
            #捕获任何异常就设置gRPC错误状态
            context.set_code(grpc.StatusCode.INTERNAL)  # 设置错误码为INTERNAL
            context.set_details(str(e))                  # 设置错误详情
            
            # 返回失败响应
            return db_service_pb2.GetProductResponse(
                success=False,
                error_message=str(e)
            )
        finally:
            #最后要归还连接到连接池
            if conn:
                self._put_connection(conn)
                
    def ListProducts(self,request,context):
        """
        获取所有商品列表
        
        参数：
            request: ListProductsRequest - 空请求（不需要任何参数）
            context: gRPC上下文对象
        
        返回：
            ListProductsResponse - 包含所有商品的列表
        """
        conn = None
        try:
            #获取连接
            conn = self._get_connection()
            #创建游标
            with conn.cursor() as cursor:
                #查询所有商品并按id排序
                cursor.execute(
                    "SELECT id, name, description, category, price, slogan, stock, created_at "
                    "FROM products ORDER BY id"
                )
                #获取所有查询的结果
                rows = cursor.fetchall() #all是返回多行数据
                #存储product对象
                products = []
                
                for row in rows:
                    product = db_service_pb2.Product(
                        id=row[0],
                        name=row[1],
                        description=row[2] or "",
                        category=row[3] or "",
                        price=float(row[4]),
                        slogan=row[5] or "",
                        stock=row[6],
                        created_at=row[7].isoformat() if row[7] else ""
                    )
                    products.append(product)
                
                #返回成功响应，包含商品列表
                return db_service_pb2.ListProductsResponse(
                    success=True,
                    products=products  # 传入整个列表
                )
        
        except Exception as e:
            #捕获异常设置错误状态
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            
            return db_service_pb2.ListProductsResponse(
                success=False,
                error_message=str(e)
            )
        finally:
            #归还连接
            if conn:
                self._put_connection(conn)
        
    def UpdateProductStock(self,request,context):
        """
        更新商品库存
        参数：
            request: UpdateProductStockRequest
                - id: 商品ID
                - stock_change: 库存变化量（负数表示减少，正数表示增加）
            context: gRPC上下文对象
        
        返回：
            UpdateProductStockResponse - 包含新的库存数量
        """
        conn = None
        try:
            #获取数据库连接
            conn = self._get_connection()
            #创建游标
            with conn.cursor() as cursor:
                #查询当前库存
                cursor.execute(
                    "SELECT stock FROM products WHERE id = %s",
                    (request.id,)
                )
                row = cursor.fetchone()
                
                #检查商品是否存在
                if not row:
                    return db_service_pb2.UpdateProductStockResponse(
                        success=False,
                        error_message=f"Product with id {request.id} not found"
                    )
                # 计算新库存
                current_stock = row[0] #当前库存
                
                new_stock = current_stock + request.stock_change # 新库存
                #检查库存是否充足
                if new_stock<0:
                    return db_service_pb2.UpdateProductStockResponse(
                        success=False,
                        error_message=f"Insufficient stock. Available: {current_stock}, Requested: {-request.stock_change}"
                    )
                
                #更新库存
                cursor.execute(
                    "UPDATE products SET stock = %s WHERE id = %s",
                    (new_stock, request.id)
                )
                #记得commit
                conn.commit()
                
                #返回成功响应，包含新库存
                return db_service_pb2.UpdateProductStockResponse(
                    success=True,
                    new_stock=new_stock
                )
                
        except Exception as e:
            #发生异常要回滚
            if conn:
                conn.rollback() #回滚事务
            #设置gRPC响应的状态码，告诉客户端，这次请求的状态码是 INTERNAL
            context.set_code(grpc.StatusCode.INTERNAL) 
            #附上一条详细信息，告诉客户端具体是什么错误
            context.set_details(str(e))
            
            return db_service_pb2.UpdateProductStockResponse(
                success=False,
                error_message=str(e)
            )
        finally:
            # 第9步：归还连接
            if conn:
                self._put_connection(conn)
    
    # Users ===========================
    def CreateUser(self,request,context):
        """
        创建新用户（用户注册）
        
        参数：
            request: CreateUserRequest - 包含新用户的sid, username, email, password_hash
            context: gRPC上下文对象
        
        返回：
            CreateUserResponse - 包含新用户的ID或错误信息
        """
        conn = None
        try:
            #获取连接
            conn = self._get_connection()
            with conn.cursor() as cursor:
                #执行INSERT，并将新用户的ID返回
                cursor.execute(
                        "INSERT INTO users (sid, username, email, password_hash) "
                        "VALUES (%s, %s, %s, %s) RETURNING id",
                        (request.sid, request.username, request.email, request.password_hash)
                    )
                
                #返回用户id
                user_id = cursor.fetchone()[0] #fetchone()返回一个元组(id,)，id只取第一个元素
                conn.commit()
                #返回成功相应
                return db_service_pb2.CreateUserResponse(
                    success=True,
                    user_id=user_id
                )
        except psycopg2.IntegrityError as e:
            # IntegrityError是完整性错误
            #这种错误通常发生在违反了数据库的唯一性约束时（例如，用户名、学号或邮箱已存在）
            if conn:
                conn.rollback() #注册失败，回滚事务
            
            #错误信息
            error_msg = "Username, email, or SID already exists"
            return db_service_pb2.CreateUserResponse(
                success=False,
                error_message=error_msg
            )
        except Exception as e:
            #捕获其他异常
            if conn:
                conn.rollback()  # 出现未知错误，回滚
            
            context.set_code(grpc.StatusCode.INTERNAL) # 设置gRPC状态码
            context.set_details(str(e))                 # 设置详细错误信息
            
            return db_service_pb2.CreateUserResponse(
                success=False,
                error_message=str(e)
            )
        finally:
            # 连接归还
            if conn:
                self._put_connection(conn) 
                
    def GetUser(self, request, context):
        """
        根据用户ID获取用户信息
        
        参数：
            request: GetUserRequest - 包含要查询的用户ID
            context: gRPC上下文对象
        
        返回：
            GetUserResponse - 包含用户信息或错误信息
        """
        conn = None  
        try:
            # 获取连接
            conn = self._get_connection()
            
            with conn.cursor() as cursor:  
                # SELECT根据用户ID查找用户
                cursor.execute(
                    "SELECT id, sid, username, email, password_hash, created_at "
                    "FROM users WHERE id = %s",
                    (request.id,) 
                )
                
               
                row = cursor.fetchone()  #取单行数据
                
                #检查是否找到了用户
                if row:
                    # 如果找到，构造User消息对象
                    user = db_service_pb2.User(
                        id=row[0],                
                        sid=row[1],               
                        username=row[2],          
                        email=row[3] or "",       
                        password_hash=row[4],     
                        created_at=row[5].isoformat() if row[5] else ""  
                    )
                    
                    #返回成功响应，包含User对象
                    return db_service_pb2.GetUserResponse(
                        success=True,
                        user=user
                    )
                else:
                    #如果未找到，返回失败
                    return db_service_pb2.GetUserResponse(
                        success=False,
                        error_message=f"User with id {request.id} not found"
                    )
                    
        except Exception as e:
            #捕获异常并设置错误状态
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            
            return db_service_pb2.GetUserResponse(
                success=False,
                error_message=str(e)
            )
            
        finally:
            # 归还连接
            if conn:
                self._put_connection(conn)
                
    def GetUserByUsername(self, request, context):
        """
        根据用户名获取用户信息（用于登录验证）
        
        参数：
            request: GetUserByUsernameRequest - 包含要查询的用户名
            context: gRPC上下文对象
        
        返回：
            GetUserResponse - 包含用户信息或错误信息
        """
        conn = None  # 初始化连接
        try:
            conn = self._get_connection()
            
            with conn.cursor() as cursor:  
                cursor.execute(
                    "SELECT id, sid, username, email, password_hash, created_at "
                    "FROM users WHERE username = %s",
                    (request.username,)  # 根据用户名查询
                )
                
                #获取查询结果
                row = cursor.fetchone()
                
                #检查是否找到了用户
                if row:
                    #构造User对象
                    user = db_service_pb2.User(
                        id=row[0],
                        sid=row[1],
                        username=row[2],
                        email=row[3] or "",
                        password_hash=row[4],
                        created_at=row[5].isoformat() if row[5] else ""
                    )
                    
                    #返回成功响应
                    return db_service_pb2.GetUserResponse(
                        success=True,
                        user=user
                    )
                else:
                    #未找到用户，返回失败
                    return db_service_pb2.GetUserResponse(
                        success=False,
                        error_message=f"User '{request.username}' not found"
                    )
                    
        except Exception as e:
            #捕获异常
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            
            return db_service_pb2.GetUserResponse(
                success=False,
                error_message=str(e)
            )
            
        finally:
            if conn:
                self._put_connection(conn)     
    
    def UpdateUser(self,request,context):
        """
        更新用户信息（邮箱或密码）
        
        参数：
            request: UpdateUserRequest - 包含用户ID以及可选的email和password_hash
            context: gRPC上下文对象
        
        返回：
            UpdateUserResponse - 只包含成功或失败的状态
        """
        conn = None 
        try:
            conn = self._get_connection()
            
            with conn.cursor() as cursor:
                updates = []  # 用于存储 "column = %s" 这样的字符串片段
                params = []   # 用于存储要更新的值，顺序必须与updates列表对应
                #检查请求是否包含‘email’字段
                if request.HasField('email'):
                    updates.append("email = %s")  # 添加SQL片段
                    params.append(request.email)  # 添加对应的值
                #检查请求中是否包含‘password_hash’字段
                if request.HasField('password_hash'):
                    updates.append("password_hash = %s")  # 添加SQL片段
                    params.append(request.password_hash)  # 添加对应的值
                #检查是否有任何需要更新的字段
                if not updates:
                    # 如果用户发起请求但没有提供任何要更新的字段，则返回错误
                    return db_service_pb2.UpdateUserResponse(
                        success=False,
                        error_message="No fields to update"
                    )
                #将用户ID添加到参数列表的末尾，用于WHERE子句
                params.append(request.id)
                #使用join()将updates列表拼接成最终的SET子句
                sql = f"UPDATE users SET {', '.join(updates)} WHERE id = %s"
                
                #执行该语句
                cursor.execute(sql, params)
                conn.commit()
                
                #！！检查是否有行被更新。如果rowcount为0，说明提供的用户ID不存在
                if cursor.rowcount == 0:
                    return db_service_pb2.UpdateUserResponse(
                        success=False,
                        error_message=f"User with id {request.id} not found or no changes made"
                    )
                #返回成功响应
                return db_service_pb2.UpdateUserResponse(success=True)
        except Exception as e:
            #发生异常回滚
            if conn:
                conn.rollback()
            
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            
            return db_service_pb2.UpdateUserResponse(
                success=False,
                error_message=str(e)
            )
            
        finally:
            if conn:
                self._put_connection(conn)
    
    def DeleteUser(self, request, context):
        """
        删除用户
        
        参数：
            request: DeleteUserRequest - 包含要删除的用户ID
            context: gRPC上下文对象
        
        返回：
            DeleteUserResponse - 只包含成功或失败的状态
        """
        conn = None 
        try:
            conn = self._get_connection()  
            
            with conn.cursor() as cursor:  
                # 执行DELETE，根据用户ID删除用户
                cursor.execute(
                    "DELETE FROM users WHERE id = %s", 
                    (request.id,)
                )
                
                conn.commit() 
                
                #检查是否有行被删除。如果rowcount为0，说明用户ID不存在
                if cursor.rowcount == 0:
                    return db_service_pb2.DeleteUserResponse(
                        success=False,
                        error_message=f"User with id {request.id} not found"
                    )
                
                #返回成功响应
                return db_service_pb2.DeleteUserResponse(success=True)
                
        except Exception as e:
            #发生异常回滚
            if conn:
                conn.rollback()
            
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            
            return db_service_pb2.DeleteUserResponse(
                success=False,
                error_message=str(e)
            )
            
        finally:
            if conn:
                self._put_connection(conn)
                
    #Orders ===========================
    def CreateOrder(self, request, context):
        """
        创建新订单
        
        参数：
            request: CreateOrderRequest - 包含user_id, product_id, quantity, total_price
            context: gRPC上下文对象
        
        返回：
            CreateOrderResponse - 包含新创建的订单ID或错误信息
        """
        conn = None
        try:
            conn = self._get_connection()
            
            with conn.cursor() as cursor:
                #验证订单数是否在1-3之间
                if not (1 <= request.quantity <= 3):
                    return db_service_pb2.CreateOrderResponse(
                        success=False,
                        error_message="Order quantity must be between 1 and 3"
                    )
                #执行INSERT语句，并返回新订单的ID
                cursor.execute(
                    "INSERT INTO orders (user_id, product_id, quantity, total_price) "
                    "VALUES (%s, %s, %s, %s) RETURNING id",
                    (request.user_id, request.product_id, request.quantity, request.total_price)
                )
                
                #获取新订单的ID
                order_id = cursor.fetchone()[0]
                
                conn.commit()
                
                #返回成功响应
                return db_service_pb2.CreateOrderResponse(
                    success=True,
                    order_id=order_id
                )
        except psycopg2.IntegrityError as e:
            # 捕获完整性错误
            #可能发生在user_id 或 product_id 在数据库中不存在时，违反了外键约束
            if conn:
                conn.rollback()
            
            return db_service_pb2.CreateOrderResponse(
                success=False,
                error_message="Invalid user_id or product_id. The specified user or product does not exist."
            )      
        except Exception as e:
            #捕获其他所有异常
            if conn:
                conn.rollback()
            
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            
            return db_service_pb2.CreateOrderResponse(
                success=False,
                error_message=str(e)
            )
            
        finally:
            if conn:
                self._put_connection(conn)  
                
    def GetOrder(self, request, context):
        """
        根据订单ID获取订单信息
        
        参数：
            request: GetOrderRequest - 包含要查询的订单ID
            context: gRPC上下文对象
        
        返回：
            GetOrderResponse - 包含订单信息或错误信息
        """
        conn = None 
        try:
            conn = self._get_connection() 
            
            with conn.cursor() as cursor:
                #SELECT查询
                cursor.execute(
                    "SELECT id, user_id, product_id, quantity, total_price, created_at "
                    "FROM orders WHERE id = %s",
                    (request.id,)
                )
                
                row = cursor.fetchone()
                
                #检查是否找到了订单
                if row:
                    #构造Order消息对象
                    order = db_service_pb2.Order(
                        id=row[0],
                        user_id=row[1],
                        product_id=row[2],
                        quantity=row[3],
                        total_price=float(row[4]),  # 将Decimal转为float
                        created_at=row[5].isoformat() if row[5] else ""
                    )
                    
                    #返回成功响应
                    return db_service_pb2.GetOrderResponse(
                        success=True,
                        order=order
                    )
                else:
                    #未找到订单，返回失败
                    return db_service_pb2.GetOrderResponse(
                        success=False,
                        error_message=f"Order with id {request.id} not found"
                    )
                    
        except Exception as e:
            #捕获异常
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            
            return db_service_pb2.GetOrderResponse(
                success=False,
                error_message=str(e)
            )
            
        finally:
            if conn:
                self._put_connection(conn)
                
    def ListOrdersByUser(self, request, context):
        """
        获取某个用户的所有订单列表
        
        参数：
            request: ListOrdersByUserRequest - 包含要查询的user_id
            context: gRPC上下文对象
        
        返回：
            ListOrdersByUserResponse - 包含该用户的所有订单列表
        """
        conn = None
        try:
            conn = self._get_connection()
            
            with conn.cursor() as cursor:
                #SELECT查询，根据 user_id 筛选，并按创建时间降序排序
                cursor.execute(
                    "SELECT id, user_id, product_id, quantity, total_price, created_at "
                    "FROM orders WHERE user_id = %s ORDER BY created_at DESC",
                    (request.user_id,)
                )
                
                #获取所有查询结果
                rows = cursor.fetchall()  #获取多行数据
                
                orders = []  #创建一个空列表来存储订单
                #遍历查询结果
                for row in rows:
                    #构造Order对象并添加到列表中
                    order = db_service_pb2.Order(
                        id=row[0],
                        user_id=row[1],
                        product_id=row[2],
                        quantity=row[3],
                        total_price=float(row[4]),
                        created_at=row[5].isoformat() if row[5] else ""
                    )
                    orders.append(order)
                
                #返回成功响应，包含订单列表
                return db_service_pb2.ListOrdersByUserResponse(
                    success=True,
                    orders=orders
                )
                
        except Exception as e:
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            
            return db_service_pb2.ListOrdersByUserResponse(
                success=False,
                error_message=str(e)
            )
            
        finally:
            if conn:
                self._put_connection(conn)
    def DeleteOrder(self, request, context):
        """
        根据订单ID删除订单
        
        参数：
            request: DeleteOrderRequest - 包含要删除的订单ID
            context: gRPC上下文对象
        
        返回：
            DeleteOrderResponse - 只包含成功或失败的状态
        """
        conn = None  
        try:
            conn = self._get_connection()  
            
            with conn.cursor() as cursor: 
                #执行DELETE
                cursor.execute(
                    "DELETE FROM orders WHERE id = %s",
                    (request.id,)
                )
                
                conn.commit() 
                
                #检查是否有行被删除
                if cursor.rowcount == 0:
                    #如果没有行被影响，说明订单ID不存在
                    return db_service_pb2.DeleteOrderResponse(
                        success=False,
                        error_message=f"Order with id {request.id} not found"
                    )
                
                #返回成功响应
                return db_service_pb2.DeleteOrderResponse(success=True)
                
        except Exception as e:
            #捕获异常并回滚
            if conn:
                conn.rollback()
            
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            
            return db_service_pb2.DeleteOrderResponse(
                success=False,
                error_message=str(e)
            )
            
        finally:
            if conn:
                self._put_connection(conn)             
                
def main():
    """启动grpc服务器"""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    db_service_pb2_grpc.add_DatabaseServiceServicer_to_server(
        DatabaseService(),
        server
    )
    #监听端口
    port = os.getenv('DB_SERVICE_PORT','50051')
    server.add_insecure_port(f'[::]:{port}')
    server.start()
    server.wait_for_termination()
    
if __name__ == '__main__':
    main()