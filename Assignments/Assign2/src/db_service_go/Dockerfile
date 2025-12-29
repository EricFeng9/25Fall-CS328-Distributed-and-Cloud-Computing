
#使用官方的 golang 镜像
FROM golang:1.22-alpine AS builder

# 安装 protoc 编译器
RUN apk add --no-cache protobuf-dev

# 安装 gRPC Go 插件
# 这些protoc插件，用于生成 Go 语言特有的 gRPC 代码
RUN go install google.golang.org/protobuf/cmd/protoc-gen-go@v1.34.2
RUN go install google.golang.org/grpc/cmd/protoc-gen-go-grpc@v1.4.0

WORKDIR /app

# 将 proto 文件复制到构建环境中
COPY db/db_service.proto ./db/

# 使用 protoc 生成 Go gRPC 代码
# --go_out: 生成 protobuf 消息相关的代码 (structs, etc.)
# --go-grpc_out: 生成 gRPC 服务和客户端接口相关的代码
RUN protoc --go_out=./ --go-grpc_out=./ ./db/db_service.proto

# 复制 Go 模块文件和源代码
COPY go.mod ./
COPY main.go ./

#运行go mod tidy来确保 go.mod 和 go.sum 文件是最新的
RUN go mod tidy

# 编译 Go 应用
# CGO_ENABLED=0 是为了构建一个静态链接的可执行文件，不依赖 C 库
# -o /db_service: 指定输出的二进制文件名为 /db_service
RUN CGO_ENABLED=0 go build -o /db_service .


#使用 scratch 镜像创建一个空白镜像，除了复制进去的东西外什么都没有。
FROM scratch

#从 builder 阶段复制编译好的二进制文件到最终镜像中
COPY --from=builder /db_service /db_service

# 暴露 gRPC 端口
EXPOSE 50051
#启动命令
ENTRYPOINT ["/db_service"]