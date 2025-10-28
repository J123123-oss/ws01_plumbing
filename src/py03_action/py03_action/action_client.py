"""  
    需求：编写动作客户端实现，可以提交一个整型数据到服务端，并处理服务端的连续反馈以及最终返回结果。
    步骤：
        1.导包；
        2.初始化 ROS2 客户端；
        3.定义节点类；
            3-1.创建动作客户端；
            3-2.发送请求；
            3-3.处理目标发送后的反馈；
            3-4.处理连续反馈；
            3-5.处理最终响应。
        4.调用spin函数，并传入节点对象；
        5.释放资源。

"""

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from base_interfaces_demo.action import Progress

class ActionClient_1(Node):
    def __init__(self):
        super().__init__('action_client')
        self.action_client = ActionClient(self, Progress, 'get_sum')
        self.get_logger().info('动作客户端节点已启动...')
    

    def send_goal(self, num):
        goal_msg = Progress.Goal()
        goal_msg.num = num
        self.action_client.wait_for_server()
        self.send_goal_future = self.action_client.send_goal_async(goal_msg, feedback_callback=self.feedback_callback)
        self.send_goal_future.add_done_callback(self.goal_response_callback)

    def feedback_callback(self, feedback_msg):
        self.get_logger().info(f'当前进度: {feedback_msg.progress}%')

    def goal_response_callback(self, goal_response):
        if goal_response.accepted:
            self.get_logger().info('目标已接受，等待结果...')
            self.send_goal_future.add_done_callback(self.result_callback)
        else:
            self.get_logger().info('目标被拒绝')

    def result_callback(self, result):
        self.get_logger().info(f'最终结果: {result.sum}')

def main(args=None):
    rclpy.init(args=args)
    ac1 = ActionClient_1()
    ac1.send_goal(10)
    rclpy.spin(ac1)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
