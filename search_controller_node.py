from rclpy.node import Node
from rclpy import init, spin
from std_msgs.msg import String
from geometry_msgs.msg import PointStamped

class SearchController(Node):
    def __init__(self):
        super().__init__('search_controller')
        self.target_label = None
        self.latest_point = None

        self.create_subscription(String, '/search_label', self.set_target, 10)
        self.create_subscription(String, '/yolo_label', self.label_callback, 10)
        self.create_subscription(PointStamped, '/goal_point', self.point_callback, 10)

        self.get_logger().info("🔎 Search Controller Started")

    def set_target(self, msg):
        self.target_label = msg.data
        self.get_logger().info(f"🎯 User requested: '{self.target_label}'")

    def label_callback(self, msg):
        if self.target_label and msg.data == self.target_label:
            self.get_logger().info(f"✅ Target detected: {msg.data}")
            if self.latest_point:
                x = self.latest_point.point.x
                y = self.latest_point.point.y
                self.get_logger().info(f"📍 Coordinates: ({x:.2f}, {y:.2f})")

    def point_callback(self, msg):
        self.latest_point = msg

def main(args=None):
    init(args=args)
    node = SearchController()
    spin(node)
    node.destroy_node()

if __name__ == '__main__':
    main()
