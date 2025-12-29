import os
import grpc
from concurrent import futures
from confluent_kafka import Producer

import logging_service_pb2
import logging_service_pb2_grpc

class LoggingService(logging_service_pb2_grpc.LoggingServiceServicer):
    """
    gRPC服务器 (处理客户端流式RPC)
    """
    def __init__(self):
        #初始化Kafka Producer
        #从环境变量获取Kafka服务器地址，'kafka:9092'是Docker内部网络中的地址
        kafka_bootstrap_servers = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'kafka:9092')
        #创建Producer
        #bootstrap.servers是“引导服务器”
        #只需要知道至少一个 Kafka 服务器的地址，它就能自动发现集群中其他的服务器
        self.producer = Producer({'bootstrap.servers': kafka_bootstrap_servers})
        #定义要发送到的Kafka主题
        self.kafka_topic = 'log-channel'
        print(f"Kafka Producer initialized. Server: {kafka_bootstrap_servers}, Topic: {self.kafka_topic}")
    def SendLogs(self, request_iterator, context):
        """
        处理客户端流式RPC请求
        
        参数：
            request_iterator: 一个迭代器，gRPC运行时会用它来接收客户端发送的LogEntry流
            context: gRPC上下文对象
        
        返回：
            LogResponse: 包含处理结果的单个响应
        """
        message_count = 0  #记录收到的日志数量
        try:
            #遍历迭代器，处理每一条传入的日志消息
            for log_entry in request_iterator:
                message_count += 1
                #构造要发送到Kafka的日志消息字符串
                log_message_str = (
                    f"[{log_entry.timestamp}] "
                    f"[{log_entry.service_name}] "
                    f"[{log_entry.level.upper()}] "
                    f"- {log_entry.message}"
                )
                #使用Kafka Producer异步发送消息
                #.produce() 是非阻塞的，它会把消息放到内部缓冲区然后立即返回
                self.producer.produce(
                    self.kafka_topic,               # 目标主题
                    log_message_str.encode('utf-8') 
                )
        except Exception as e:
            #如果发生错误
            print(f" Error during log stream processing: {e}")
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"An error occurred: {e}")
            #!!这里即使出错，也要返回已处理的消息数量
            return logging_service_pb2.LogResponse(
                success=False, 
                messages_received=message_count
            )
        
        finally:
            # 无论成功还是失败，都得将所有缓冲的的消息发送出去
            self.producer.flush()
            print(f"Client stream disconnected. Total logs received: {message_count}. Flushed Kafka producer.")
        #当客户端关闭流时，for循环结束，返回一个最终的响应
        return logging_service_pb2.LogResponse(
            success=True,
            messages_received=message_count
        )

def main():
    """启动gRPC服务器"""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    logging_service_pb2_grpc.add_LoggingServiceServicer_to_server(
        LoggingService(), server
    )
    
    # 监听端口，使用50052，DB Service用的是50051
    port = os.getenv('LOGGING_SERVICE_PORT', '50052')
    server.add_insecure_port(f'[::]:{port}')
    
    print(f"Logging Service started on port {port}")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    main()