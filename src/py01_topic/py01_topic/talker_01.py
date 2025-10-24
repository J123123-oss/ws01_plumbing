"""  
    需求：以某个固定频率发送文本“hello world!”，文本后缀编号，每发送一条消息，编号递增1。
    步骤：
        1.导包；
        2.初始化 ROS2 客户端；
        3.定义节点类；
            3-1.创建发布方；
            3-2.创建定时器；
            3-3.组织消息并发布。
        4.调用spin函数，并传入节点对象；
        5.释放资源。
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import String  # 导入 String 消息类型
from base_interfaces_demo.msg import Student  # 导入自定义消息类型 Student

class Publisher(Node):
    def __init__(self):
        super().__init__('talker_01')  # 初始化节点，命名为 talker_01
        self.publisher_ = self.create_publisher(String, 'test_topic', 10)  # 创建发布方，发布 String 类型消息，主题名为 chatter
        timer_period = 0.5  # 定义定时器周期，单位为秒
        self.timer = self.create_timer(timer_period, self.timer_callback)  # 创建定时器，周期为 timer_period，回调函数为 timer_callback
        self.i = 0  # 初始化消息编号
        Student_msg = Student()  # 创建 Student 消息对象
        Student_msg.name = "Tom"
        Student_msg.age = 18
        Student_msg.height = 1.75
        self.get_logger().info(f'Student info: name={Student_msg.name}, age={Student_msg.age}, height={Student_msg.height}')  # 打印 Student 消息内容

    def timer_callback(self):
        msg = String()  # 创建 String 消息对象
        msg.data = f'hello world! {self.i}'  # 组织消息内容
        self.publisher_.publish(msg)  # 发布消息
        self.get_logger().info(f'Publishing: "{msg.data}"')  # 打印日志信息
        self.i += 1  # 消息编号递增
def main():
    rclpy.init()
    talker = Publisher()  # 创建节点对象
    rclpy.spin(talker)  # 调用 spin 函数，传入
    rclpy.shutdown()

if __name__ == '__main__':
    main()