# search_controller_node.py
from rclpy.node import Node
from rclpy import init, spin
from std_msgs.msg import String
from geometry_msgs.msg import PointStamped

class SearchController(Node):
    def __init__(self):
        super().__init__('search_controller')
        self.target_label = None
        self.label_sub = self.create_subscription(String, '/yolo_label', self.label_callback, 10)
        self.point_sub = self.create_subscription(PointStamped, '/goal_point', self.point_callback, 10)
        self.label_pub = self.create_publisher(String, '/search_label', 10)
        self.latest_point = None

        self.get_logger().info("🔎 Search Controller Node Started")

    def label_callback(self, msg):
        if self.target_label and msg.data == self.target_label:
            self.get_logger().info(f"✅ Target '{msg.data}' detected!")
            if self.latest_point:
                self.get_logger().info(f"📍 Location: ({self.latest_point.point.x:.1f}, {self.latest_point.point.y:.1f})")
                # You can send a Nav2 goal here later

    def point_callback(self, msg):
        self.latest_point = msg

    def set_target(self, label):
        self.target_label = label
        self.label_pub.publish(String(data=label))
        self.get_logger().info(f"🎯 Searching for: {label}")

def main(args=None):
    init(args=args)
    node = SearchController()
    spin(node)
    node.destroy_node()
