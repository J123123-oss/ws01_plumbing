"""  
    需求：编写动作服务端实习，可以提取客户端请求提交的整型数据，并累加从1到该数据之间的所有整数以求和，
       每累加一次都计算当前运算进度并连续反馈回客户端，最后，在将求和结果返回给客户端。
    步骤：
        1.导包；
        2.初始化 ROS2 客户端；
        3.定义节点类；
            3-1.创建动作服务端；
            3-2.生成连续反馈；
            3-3.生成最终响应。
        4.调用spin函数，并传入节点对象；
        5.释放资源。
"""
import rclpy
import time
from rclpy.node import Node
from rclpy.action import ActionServer

from base_interfaces_demo.action import Progress

class ActionServer_1(Node):
    def __init__(self):
        super().__init__('action_server')
        self.action_server = ActionServer(
            self,
            Progress,
            'get_sum',
            self.execute_callback)
        self.get_logger().info('动作服务端节点已启动...')

    def execute_callback(self, goal_handle):
        self.get_logger().info('start executing action...')
        feedback_msg = Progress.Feedback()

        sum = 0 
        for i in range(1, goal_handle.request.num + 1):
            sum += i
            feedback_msg.progress = int(i / goal_handle.request.num)
            self.get_logger().info(f'当前进度: {feedback_msg.progress}%')
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(0.5)
        goal_handle.succeed()
        result = Progress.Result()
        result.sum = sum
        self.get_logger().info('action execute complete.')

        return result

def main(args=None):
    rclpy.init(args=args)
    at1 = ActionServer_1()
    rclpy.spin(at1)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
