
import sys
import rclpy
from rclpy.node import Node
from base_interfaces_demo.srv import AddInts  # 导入自定义服务类型 AddInts

class CLIENT_TEST(Node):
    def __init__(self):
        super().__init__('client_test')  # 初始化节点，命名为 client_test
        self.client = self.create_client(AddInts, 'add_ints')

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('服务端未连接，等待中...')
        self.req1 = AddInts.Request()

    def send_request(self):
        self.req1.num1 = int(sys.argv[1])
        self.req1.num2 = int(sys.argv[2])
        self.future = self.client.call_async(self.req1)

def main():
    rclpy.init()
    client = CLIENT_TEST()
    client.send_request()

    while rclpy.ok():
        rclpy.spin_once(client)
        if client.future.done():
            try:
                response = client.future.result()
            except Exception as e:
                client.get_logger().info(f'服务调用失败 {e}')
            else:
                client.get_logger().info(f'请求数据：num1={client.req1.num1}, num2={client.req1.num2}，响应结果：sum={response.sum}')
            break

    client.destroy_node()
    rclpy.shutdown()
