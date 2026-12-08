import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class TargetPublisher(Node):
    def __init__(self):
        super().__init__("target_publisher")
        
        self.publishers_ = self.create_publisher(Int32, '/target_x' , 10)
        
        self.timer = self.create_timer(1 , self.timer_callback)
        
        self.target_positions = [0, 289, 290, 320, 350, 351, 639, -1, 640]
        
        self.index = 0
        
    def timer_callback(self):

        msg = Int32()

        msg.data = self.target_positions[self.index]

        self.publishers_.publish(msg)

        self.get_logger().info(f"Publishing: {msg.data}")

        self.index += 1
        
        if self.index == len(self.target_positions):
            self.index = 0
        
def main(args=None):
    rclpy.init(args=args)
    node = TargetPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()