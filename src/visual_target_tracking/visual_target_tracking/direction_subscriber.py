import rclpy
from rclpy.node import Node
from visual_target_tracking_interfaces.msg import TargetInfo


class DirectionSubscriber(Node):
    
    def __init__(self):
        super().__init__("direction_subscriber")
        
        self.subscribers_ = self.create_subscription(TargetInfo,"/target_info",self.listener_callback,10)
        
        
    def listener_callback(self, msg):
        
        if msg.detected is False:
            self.get_logger().info(f"Detected: {msg.detected} | NO_TARGET")
        
        else:
            x = msg.center_x
            if x < 0 or x >= 640:
                self.get_logger().info(f"Detected: {msg.detected} | Target x: {x}   Direction: INVALID")
                    
            elif x < 290:
                self.get_logger().info(f"Detected: {msg.detected} | Target x: {x}   Direction: LEFT")
                    
            elif x <= 350:
                self.get_logger().info(f"Detected: {msg.detected} | Target x: {x}   Direction: CENTER")
                    
            else:
                self.get_logger().info(f"Detected: {msg.detected} | Target x: {x}   Direction: RIGHT")
            
            
        
            
    
    
def main(args=None):
    rclpy.init(args=args)
    
    node = DirectionSubscriber()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()
    