"""  
    需求：编写服务端，接收客户端发送请求，提取其中两个整型数据，相加后将结果响应回客户端。
    步骤：
        1.导包；
        2.初始化 ROS2 客户端；
        3.定义节点类；
            3-1.创建服务端；
            3-2.处理请求数据并响应结果。
        4.调用spin函数，并传入节点对象；
        5.释放资源。

"""
import rclpy
from rclpy.node import Node
from base_interfaces_demo.srv import AddInts  # 导入自定义服务类型 AddInts

class SERVER_TEST(Node):
    def __init__(self):
        super().__init__('server_test')  # 初始化节点，命名为 server_test
        # 3-1.创建服务端；
        self.srv = self.create_service(AddInts, 'add_ints', self.add_ints_callback)
        self.get_logger().info('服务端创建，等待客户端请求！')

    def add_ints_callback(self, request, response):
        # 3-2.处理请求数据并响应结果。
        response.sum = request.num1 + request.num2
        self.get_logger().info(f'接收到请求数据：num1={request.num1}, num2={request.num2}，响应结果：sum={response.sum}')
        return response
    
def main():
    rclpy.init()
    server = SERVER_TEST()
    rclpy.spin(server)
    rclpy.shutdown()

if __name__ == '__main__':
    main()