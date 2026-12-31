import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image
from cv_bridge import CvBridge, CvBridgeError
import cv2
from visual_target_tracking.target_detector import detect_target
from visual_target_tracking_interfaces.msg import TargetInfo

class CameraSubscriber(Node):

    def __init__(self):
        super().__init__("camera_subscriber")

        self.bridge = CvBridge()
        self.frame_count = 0

        # TODO 1: Create image subscription
        self.subscription = self.create_subscription(
            Image,
            "/camera/image_raw",
            self.image_callback,
            qos_profile_sensor_data
        )

        self.get_logger().info("Camera subscriber started")
        
        self.target_publisher = self.create_publisher(
            TargetInfo,
            "/target_info",
            10
        )

    def image_callback(self, msg):

        try:
            # TODO 2: Convert ROS image to BGR NumPy array
            image = self.bridge.imgmsg_to_cv2(
                msg,
                desired_encoding="bgr8"
            )

        except CvBridgeError as error:
            self.get_logger().error(str(error))
            return
        
        debug_img = image.copy()
        result = detect_target(image, debug_img)
        target_msg = TargetInfo()
        
        target_msg.header = msg.header
        target_msg.detected = result["detected"]
        target_msg.center_x = result["center_x"]
        target_msg.center_y = result["center_y"]
        target_msg.bbox_area = result["bbox_area"]
        target_msg.image_width = result["image_width"]
        target_msg.image_height = result["image_height"]
        
        self.target_publisher.publish(target_msg)
        

        self.frame_count += 1

        if self.frame_count == 1 or self.frame_count % 15 == 0:
            self.get_logger().info(
                f"Frame: {self.frame_count} | "
                f"Detected: {result['detected']} | "
                f"Center: ({result['center_x']:.2f}, "
                f"{result['center_y']:.2f}) | "
                f"BBox Area: {result['bbox_area']:.2f}"
            )
        
        cv2.imshow("Robot Live Camera", debug_img)
        cv2.waitKey(1)
        


def main():
    rclpy.init()
    node = CameraSubscriber()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        node.destroy_node()
        rclpy.try_shutdown()
        


if __name__ == "__main__":
    main()