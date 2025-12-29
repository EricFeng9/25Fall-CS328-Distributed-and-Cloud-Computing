package main

import (
	"context"
	"fmt"
	"log"
	"net"
	"os"
	"strings"
	"time"
	//导入Go的 PostgreSQL 驱动
	"github.com/jackc/pgx/v5/pgconn"
	"github.com/jackc/pgx/v5/pgxpool"
	//导入gRPC库
	"google.golang.org/grpc"
	"google.golang.org/grpc/codes"
	"google.golang.org/grpc/status"

	pb "db_service_go/db"
)

//server结构体 用于实现 gRPC 服务接口。
type server struct {
	pb.UnimplementedDatabaseServiceServer
	dbpool *pgxpool.Pool
}

// newServer 创建一个新的 server 实例。
func newServer(dbpool *pgxpool.Pool) *server {
	return &server{dbpool: dbpool}
}

//GetProduct 实现了 GetProduct RPC 方法。
//Go的函数名大写表示它是公共的。
func (s *server) GetProduct(ctx context.Context, in *pb.GetProductRequest) (*pb.GetProductResponse, error) {
	// 从连接池获取一个连接
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	//defer确保当函数返回时，连接会被释放回连接池
	defer conn.Release()
	//查询
	row := conn.QueryRow(ctx, "SELECT id, name, description, category, price, slogan, stock, created_at FROM products WHERE id = $1", in.Id)

	var p pb.Product
	var createdAt time.Time
	var price float64

	//将查询结果加载到变量中
	err = row.Scan(&p.Id, &p.Name, &p.Description, &p.Category, &price, &p.Slogan, &p.Stock, &createdAt)
	if err != nil {
		// 如果 Scan 失败，通常意味着没有找到行
		return &pb.GetProductResponse{Success: false, ErrorMessage: "Product not found"}, nil
	}
	p.Price = price
	p.CreatedAt = createdAt.Format(time.RFC3339) //将时间格式化

	return &pb.GetProductResponse{Success: true, Product: &p}, nil
}

// ListProducts 实现了 ListProducts RPC 方法。
func (s *server) ListProducts(ctx context.Context, in *pb.ListProductsRequest) (*pb.ListProductsResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	// 使用Query来获取多行结果
	rows, err := conn.Query(ctx, "SELECT id, name, description, category, price, slogan, stock, created_at FROM products ORDER BY id")
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Database query failed: %v", err)
	}
	defer rows.Close() // 确保遍历结束后关闭 rows

	var products []*pb.Product //创建一个 Product指针的切片
	for rows.Next() {
		var p pb.Product
		var createdAt time.Time
		var price float64
		if err := rows.Scan(&p.Id, &p.Name, &p.Description, &p.Category, &price, &p.Slogan, &p.Stock, &createdAt); err != nil {
			return nil, status.Errorf(codes.Internal, "Failed to scan row: %v", err)
		}
		p.Price = price
		p.CreatedAt = createdAt.Format(time.RFC3339)
		products = append(products, &p) // 将新 Product的指针加到切片中
	}

	return &pb.ListProductsResponse{Success: true, Products: products}, nil
}

// UpdateProductStock 实现了 UpdateProductStock RPC 方法。
func (s *server) UpdateProductStock(ctx context.Context, in *pb.UpdateProductStockRequest) (*pb.UpdateProductStockResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	//开启一个事务
	tx, err := conn.Begin(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to begin transaction: %v", err)
	}
	// defer 一个回滚操作。如果后续的 Commit 成功，这个 Rollback 会是一个无操作。
	// 但如果中途发生 panic 或提前 return，它会确保事务被回滚。
	defer tx.Rollback(ctx)

	var currentStock, newStock int32
	// "FOR UPDATE" 会锁定查询到的行，防止在当前事务完成前被其他并发事务修改。
	err = tx.QueryRow(ctx, "SELECT stock FROM products WHERE id = $1 FOR UPDATE", in.Id).Scan(&currentStock)
	if err != nil {
		return &pb.UpdateProductStockResponse{Success: false, ErrorMessage: "Product not found"}, nil
	}

	newStock = currentStock + in.StockChange
	if newStock < 0 {
		return &pb.UpdateProductStockResponse{Success: false, ErrorMessage: "Insufficient stock"}, nil
	}

	_, err = tx.Exec(ctx, "UPDATE products SET stock = $1 WHERE id = $2", newStock, in.Id)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to update stock: %v", err)
	}

	// 提交
	if err := tx.Commit(ctx); err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to commit transaction: %v", err)
	}

	return &pb.UpdateProductStockResponse{Success: true, NewStock: newStock}, nil
}


//  User RPCs


// CreateUser 实现了 CreateUser RPC 方法。
func (s *server) CreateUser(ctx context.Context, in *pb.CreateUserRequest) (*pb.CreateUserResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	var userID int32
	err = conn.QueryRow(ctx, "INSERT INTO users (sid, username, email, password_hash) VALUES ($1, $2, $3, $4) RETURNING id",
		in.Sid, in.Username, in.Email, in.PasswordHash).Scan(&userID)

	if err != nil {
		//检查是否是唯一性约束冲突
		if pgErr, ok := err.(*pgconn.PgError); ok && pgErr.Code == "23505" { // "23505" 是 unique_violation 的 SQLSTATE code
			return &pb.CreateUserResponse{Success: false, ErrorMessage: "Username, email, or SID already exists"}, nil
		}
		return nil, status.Errorf(codes.Internal, "Failed to create user: %v", err)
	}

	return &pb.CreateUserResponse{Success: true, UserId: userID}, nil
}

// GetUser 实现了 GetUser RPC 方法。
func (s *server) GetUser(ctx context.Context, in *pb.GetUserRequest) (*pb.GetUserResponse, error) {
	return s.getUserByField(ctx, "id", in.Id)
}

// GetUserByUsername 实现了 GetUserByUsername RPC 方法。
func (s *server) GetUserByUsername(ctx context.Context, in *pb.GetUserByUsernameRequest) (*pb.GetUserResponse, error) {
	return s.getUserByField(ctx, "username", in.Username)
}

//用于根据不同的字段（如 id 或 username）查询用户。
func (s *server) getUserByField(ctx context.Context, fieldName string, value interface{}) (*pb.GetUserResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	// 使用fmt.Sprintf构建查询语句的 WHERE
	query := fmt.Sprintf("SELECT id, sid, username, email, password_hash, created_at FROM users WHERE %s = $1", fieldName)
	row := conn.QueryRow(ctx, query, value)

	var u pb.User
	var createdAt time.Time
	err = row.Scan(&u.Id, &u.Sid, &u.Username, &u.Email, &u.PasswordHash, &createdAt)
	if err != nil {
		return &pb.GetUserResponse{Success: false, ErrorMessage: "User not found"}, nil
	}
	u.CreatedAt = createdAt.Format(time.RFC3339)

	return &pb.GetUserResponse{Success: true, User: &u}, nil
}

// UpdateUser 实现了 UpdateUser RPC 方法。
func (s *server) UpdateUser(ctx context.Context, in *pb.UpdateUserRequest) (*pb.UpdateUserResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	//动态构建 UPDATE语句 
	var queryBuilder strings.Builder
	queryBuilder.WriteString("UPDATE users SET ")
	var params []interface{}
	paramCount := 1

	//对于 proto3 的 optional 字段，Go会生成一个指向包装类型的指针 *wrapperspb.StringValue
	//需要检查它是否为 nil 来判断字段是否存在。
	if in.Email != nil {
		queryBuilder.WriteString(fmt.Sprintf("email = $%d, ", paramCount))
		params = append(params, in.GetEmail())
		paramCount++
	}
	if in.PasswordHash != nil {
		queryBuilder.WriteString(fmt.Sprintf("password_hash = $%d, ", paramCount))
		params = append(params, in.GetPasswordHash())
		paramCount++
	}

	if len(params) == 0 {
		return &pb.UpdateUserResponse{Success: false, ErrorMessage: "No fields to update"}, nil
	}

	// 移除末尾多余的,
	finalQuery := strings.TrimSuffix(queryBuilder.String(), ", ")
	//添加 WHERE 子句
	finalQuery += fmt.Sprintf(" WHERE id = $%d", paramCount)
	params = append(params, in.Id)

	result, err := conn.Exec(ctx, finalQuery, params...)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Update failed: %v", err)
	}
	if result.RowsAffected() == 0 {
		return &pb.UpdateUserResponse{Success: false, ErrorMessage: "User not found or no changes made"}, nil
	}

	return &pb.UpdateUserResponse{Success: true}, nil
}

// DeleteUser 实现了 DeleteUser RPC 方法。
func (s *server) DeleteUser(ctx context.Context, in *pb.DeleteUserRequest) (*pb.DeleteUserResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	//执行不返回行的 SQL 命令用Exec
	result, err := conn.Exec(ctx, "DELETE FROM users WHERE id = $1", in.Id)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Delete failed: %v", err)
	}
	// RowsAffected() 返回受影响的行数
	if result.RowsAffected() == 0 {
		return &pb.DeleteUserResponse{Success: false, ErrorMessage: "User not found"}, nil
	}

	return &pb.DeleteUserResponse{Success: true}, nil
}


//  Order RPCs


// CreateOrder 实现了 CreateOrder RPC 方法。
func (s *server) CreateOrder(ctx context.Context, in *pb.CreateOrderRequest) (*pb.CreateOrderResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	var orderID int32
	err = conn.QueryRow(ctx, "INSERT INTO orders (user_id, product_id, quantity, total_price) VALUES ($1, $2, $3, $4) RETURNING id",
		in.UserId, in.ProductId, in.Quantity, in.TotalPrice).Scan(&orderID)

	if err != nil {
		// 外键约束失败也会产生 pgconn.PgError
		if pgErr, ok := err.(*pgconn.PgError); ok && pgErr.Code == "23503" { // "23503" 是 foreign_key_violation
			return &pb.CreateOrderResponse{Success: false, ErrorMessage: "Invalid user_id or product_id"}, nil
		}
		return nil, status.Errorf(codes.Internal, "Failed to create order: %v", err)
	}

	return &pb.CreateOrderResponse{Success: true, OrderId: orderID}, nil
}

// GetOrder 实现了 GetOrder RPC 方法。
func (s *server) GetOrder(ctx context.Context, in *pb.GetOrderRequest) (*pb.GetOrderResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	row := conn.QueryRow(ctx, "SELECT id, user_id, product_id, quantity, total_price, created_at FROM orders WHERE id = $1", in.Id)

	var o pb.Order
	var createdAt time.Time
	var totalPrice float64
	err = row.Scan(&o.Id, &o.UserId, &o.ProductId, &o.Quantity, &totalPrice, &createdAt)
	if err != nil {
		return &pb.GetOrderResponse{Success: false, ErrorMessage: "Order not found"}, nil
	}
	o.TotalPrice = totalPrice
	o.CreatedAt = createdAt.Format(time.RFC3339)

	return &pb.GetOrderResponse{Success: true, Order: &o}, nil
}

// ListOrdersByUser 实现了 ListOrdersByUser RPC 方法。
func (s *server) ListOrdersByUser(ctx context.Context, in *pb.ListOrdersByUserRequest) (*pb.ListOrdersByUserResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	rows, err := conn.Query(ctx, "SELECT id, user_id, product_id, quantity, total_price, created_at FROM orders WHERE user_id = $1 ORDER BY created_at DESC", in.UserId)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Database query failed: %v", err)
	}
	defer rows.Close()

	var orders []*pb.Order
	for rows.Next() {
		var o pb.Order
		var createdAt time.Time
		var totalPrice float64
		if err := rows.Scan(&o.Id, &o.UserId, &o.ProductId, &o.Quantity, &totalPrice, &createdAt); err != nil {
			return nil, status.Errorf(codes.Internal, "Failed to scan row: %v", err)
		}
		o.TotalPrice = totalPrice
		o.CreatedAt = createdAt.Format(time.RFC3339)
		orders = append(orders, &o)
	}

	return &pb.ListOrdersByUserResponse{Success: true, Orders: orders}, nil
}

// DeleteOrder 实现了 DeleteOrder RPC 方法。
func (s *server) DeleteOrder(ctx context.Context, in *pb.DeleteOrderRequest) (*pb.DeleteOrderResponse, error) {
	conn, err := s.dbpool.Acquire(ctx)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Failed to acquire database connection: %v", err)
	}
	defer conn.Release()

	result, err := conn.Exec(ctx, "DELETE FROM orders WHERE id = $1", in.Id)
	if err != nil {
		return nil, status.Errorf(codes.Internal, "Delete failed: %v", err)
	}
	if result.RowsAffected() == 0 {
		return &pb.DeleteOrderResponse{Success: false, ErrorMessage: "Order not found"}, nil
	}

	return &pb.DeleteOrderResponse{Success: true}, nil
}


//  Main Function

func main() {
	//连接数据库
	//从环境变量构造数据库连接字符串
	dbUser := os.Getenv("POSTGRES_USER")
	dbPassword := os.Getenv("POSTGRES_PASSWORD")
	dbName := os.Getenv("POSTGRES_DB")
	// 注意！ host 在Docker Compose中是 postgres
	dbHost := "postgres"

	databaseURL := fmt.Sprintf("postgres://%s:%s@%s:5432/%s", dbUser, dbPassword, dbHost, dbName)

	//创建数据库连接池
	dbpool, err := pgxpool.New(context.Background(), databaseURL)
	if err != nil {
		log.Fatalf("Unable to create connection pool: %v\n", err)
	}
	//在程序退出时关闭连接池
	defer dbpool.Close()

	log.Println("Database connection pool created")

	//启动 gRPC 服务器
	//获取服务要监听的端口
	port := os.Getenv("DB_SERVICE_PORT")
	if port == "" {
		port = "50051" // 默认端口
	}
	lis, err := net.Listen("tcp", ":"+port)
	if err != nil {
		log.Fatalf("Failed to listen on port %s: %v", port, err)
	}

	//创建一个新的 gRPC 服务器
	s := grpc.NewServer()
	//将服务实现注册到 gRPC 服务器上
	pb.RegisterDatabaseServiceServer(s, newServer(dbpool))

	log.Printf("Go DB Service is listening on port %s", port)
	
	//启动服务器并开始监听请求
	if err := s.Serve(lis); err != nil {
		log.Fatalf("Failed to start gRPC server: %v", err)
	}
}