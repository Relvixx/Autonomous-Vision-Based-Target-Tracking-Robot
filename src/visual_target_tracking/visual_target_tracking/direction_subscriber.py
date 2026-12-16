import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class DirectionSubscriber(Node):
    
    def __init__(self):
        super().__init__("direction_subscriber")
        
        self.subscribers_ = self.create_subscription(Int32,"/target_x",self.listener_callback,10)
        
        
    def listener_callback(self, msg):
        x = msg.data

        
        if x < 0 or x >= 640:
            self.get_logger().info(f"Target x: {x} | Direction: INVALID")
            
        elif x < 290:
            self.get_logger().info(f"Target x: {x} | Direction: LEFT")
            
        elif x <= 350:
            self.get_logger().info(f"Target x: {x} | Direction: CENTER")
            
        else:
            self.get_logger().info(f"Target x: {x} | Direction: RIGHT")
            
    
    
def main(args=None):
    rclpy.init(args=args)
    
    node = DirectionSubscriber()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()
    