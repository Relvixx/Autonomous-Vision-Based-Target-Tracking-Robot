import rclpy
from rclpy.node import Node
from visual_target_tracking_interfaces.msg import TargetInfo
from rclpy.executors import ExternalShutdownException


class DirectionSubscriber(Node):
    
    def __init__(self):
        super().__init__("direction_subscriber")
        
        self.declare_parameter("deadband_px", 30.0)
        
        self.subscribers_ = self.create_subscription(TargetInfo,"/target_info",self.listener_callback,10)
        
        
    def listener_callback(self, msg):
        
        self.deadband = self.get_parameter("deadband_px").get_parameter_value().double_value
        
        
        if msg.detected is False:
            self.get_logger().info(f"Detected: {msg.detected} | NO_TARGET")
        
        else:
            x = msg.center_x
            width = msg.image_width
            center = width / 2.0
            left_boundary = center - self.deadband
            right_boundary = center + self.deadband
            
            if x < 0 or x >= width:
                self.get_logger().info(f"Detected: {msg.detected} | Target x: {x}   Direction: INVALID")
                    
            elif x < left_boundary:
                self.get_logger().info(f"Detected: {msg.detected} | Target x: {x}   Direction: LEFT")
                    
            elif x <= right_boundary:
                self.get_logger().info(f"Detected: {msg.detected} | Target x: {x}   Direction: CENTER")
                    
            else:
                self.get_logger().info(f"Detected: {msg.detected} | Target x: {x}   Direction: RIGHT")
            
            
        
            
    
    
def main(args=None):
    rclpy.init(args=args)
    
    node = DirectionSubscriber()
    
    try:
        rclpy.spin(node)
        
    except (KeyboardInterrupt, ExternalShutdownException):
            pass

    finally:
        node.destroy_node()
        rclpy.try_shutdown()
    