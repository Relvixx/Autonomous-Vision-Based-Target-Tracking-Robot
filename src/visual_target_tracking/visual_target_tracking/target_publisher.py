import rclpy
from rclpy.node import Node
from visual_target_tracking_interfaces.msg import TargetInfo
from rclpy.executors import ExternalShutdownException
class TargetPublisher(Node):
    def __init__(self):
        super().__init__("target_publisher")
        
        self.declare_parameter("publish_period_sec", 1.0)
        self.period = self.get_parameter("publish_period_sec").get_parameter_value().double_value
        
        self.publishers_ = self.create_publisher(TargetInfo, '/target_info' , 10)
        
        self.timer = self.create_timer(self.period , self.timer_callback)
        
        self.target_positions = [0, 289, 290, 320, 350, None, 351, 639]
        
        self.index = 0
        
    def timer_callback(self):

        msg = TargetInfo()

        position = self.target_positions[self.index]

        if position is None:
            msg.detected = False
            msg.center_x = 0.0
            msg.center_y = 0.0
            msg.bbox_area = 0.0

        else:
            msg.detected = True
            msg.center_x = float(position)
            msg.center_y = 240.0
            msg.bbox_area = 2500.0

        msg.image_width = 640
        msg.image_height = 480

        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "synthetic_camera"

        self.publishers_.publish(msg)

        self.get_logger().info(
            f"Detected: {msg.detected} | "
            f"X: {msg.center_x} | "
            f"Y: {msg.center_y} | "
            f"Area: {msg.bbox_area}"
        )

        self.index += 1

        if self.index == len(self.target_positions):
            self.index = 0

        
def main(args=None):
    rclpy.init(args=args)
    node = TargetPublisher()

    try:
        rclpy.spin(node)

    except (KeyboardInterrupt, ExternalShutdownException):
        pass

    finally:
        node.destroy_node()
        rclpy.try_shutdown()