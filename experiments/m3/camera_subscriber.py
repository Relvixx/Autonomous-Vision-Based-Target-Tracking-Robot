import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image
from cv_bridge import CvBridge, CvBridgeError
import cv2
from experiments.m2.target_detector import detect_target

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

        self.frame_count += 1

        if self.frame_count == 1 or self.frame_count % 15 == 0:
            self.get_logger().info(
                f"Frame: {self.frame_count} | "
                f"Shape: {image.shape} | "
                f"Data type: {image.dtype} |"
                f"Detected: {result["detected"]} |"
                f"Center Co-ordinate (x,y) : ({result["center_x"], result["center_y"]}) |"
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