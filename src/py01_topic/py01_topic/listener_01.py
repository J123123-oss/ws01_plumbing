"""  
    需求：订阅发布方发布的消息，并输出到终端。
    步骤：
        1.导包；
        2.初始化 ROS2 客户端；
        3.定义节点类；
            3-1.创建订阅方；
            3-2.处理订阅到的消息。
        4.调用spin函数，并传入节点对象；
        5.释放资源。
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Subscriber(Node):
    def __init__(self):
        super().__init__('listener_01')  # 初始化节点，命名为 listener_01
        self.subscription = self.create_subscription(
            String,  # 消息类型
            'test_topic',  # 订阅主题名称
            self.listener_callback,  # 回调函数
            10  # 队列长度
        )
        self.subscription  # 防止未使用变量的警告

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')  # 输出接收到的消息内容

def main():
    rclpy.init()
    listener = Subscriber()
    rclpy.spin(listener)
    rclpy.shutdown()

if __name__ == '__main__':
    main()