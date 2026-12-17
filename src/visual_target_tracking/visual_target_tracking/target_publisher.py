import rclpy
from rclpy.node import Node
from visual_target_tracking_interfaces.msg import TargetInfo
class TargetPublisher(Node):
    def __init__(self):
        super().__init__("target_publisher")
        
        self.publishers_ = self.create_publisher(TargetInfo, '/target_info' , 10)
        
        self.timer = self.create_timer(1 , self.timer_callback)
        
        self.target_positions = [0, 289, 290, 320, 350, 351, 639]
        
        self.index = 0
        
    def timer_callback(self):

        msg = TargetInfo()
        
        msg.detected = True
        msg.center_x = float(self.target_positions[self.index])
        self.index += 1
        if self.index == len(self.target_positions):
            self.index = 0
        msg.center_y = 240.0
        msg.bbox_area = 2500.0
        msg.image_width = 640
        msg.image_height = 480
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "synthetic_camera"

        self.publishers_.publish(msg)

        """self.get_logger().info(f"Publishing: {msg.detected}")
        self.get_logger().info(f"Publishing: {msg.center_x}")
        self.get_logger().info(f"Publishing: {msg.center_y}")
        self.get_logger().info(f"Publishing: {msg.bbox_area}")
        self.get_logger().info(f"Publishing: {msg.image_width}")
        self.get_logger().info(f"Publishing: {msg.image_height}")
        self.get_logger().info(f"Publishing: {msg.header.stamp}")
        self.get_logger().info(f"Publishing: {msg.header.frame_id}")"""
        
        self.get_logger().info(
            f"Detected: {msg.detected} | "
            f"X: {msg.center_x} | Y: {msg.center_y} | "
            f"Area: {msg.bbox_area} |" 
            f"Image Width: {msg.image_width} |"
            f"Image Height: {msg.image_height} |"
            f"Stamp: {msg.header.stamp} |" 
            f"Frame-ID: {msg.header.frame_id}"
            )
            
        
def main(args=None):
    rclpy.init(args=args)
    node = TargetPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()