import streamlit as st
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from sensor_msgs.msg import Image
from geometry_msgs.msg import PointStamped
from cv_bridge import CvBridge
import numpy as np

# Initialize ROS only once
if not rclpy.ok():
    rclpy.init()

class StreamlitSearchBot(Node):
    def __init__(self):
        super().__init__('searchbot_ui')
        self.label_pub = self.create_publisher(String, '/search_label', 10)
        self.image_sub = self.create_subscription(Image, '/yolov8/image_annotated', self.image_callback, 10)
        self.label_sub = self.create_subscription(String, '/yolo_label', self.label_callback, 10)
        self.goal_sub = self.create_subscription(PointStamped, '/goal_point', self.goal_callback, 10)

        self.bridge = CvBridge()
        self.last_image = None
        self.last_label = None
        self.last_coords = None

    def image_callback(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            self.last_image = cv_image
        except Exception as e:
            self.get_logger().error(f"Image error: {e}")

    def label_callback(self, msg):
        self.last_label = msg.data

    def goal_callback(self, msg):
        x = msg.point.x
        y = msg.point.y
        self.last_coords = (x, y)

# Create and spin node
node = StreamlitSearchBot()

# Dark mode style
st.set_page_config(page_title="SearchBot UI", layout="centered")
st.markdown("""
    <style>
    html, body {
        background-color: #0f1117;
        color: white;
    }
    .stTextInput > div > input {
        background-color: #222;
        color: white;
        border: 1px solid #555;
    }
    .stButton > button {
        background-color: #444;
        color: white;
        border: none;
    }
    .stAlert {
        background-color: #1c1e24;
        border-left: 5px solid green;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🔍 SearchBot Control Panel")
st.markdown("Enter an object to search for and track its coordinates!")

# Label entry
with st.form("search_form"):
    label = st.text_input("Enter target object label", placeholder="e.g. box or rack")
    submitted = st.form_submit_button("Send to Robot")
    if submitted and label.strip() != "":
        msg = String()
        msg.data = label.strip()
        node.label_pub.publish(msg)
        st.success(f"✅ Sent: '{label}' to /search_label")

# Spin multiple times to receive updates
for _ in range(10):
    rclpy.spin_once(node, timeout_sec=0.1)

# Feedback section
st.markdown("---")
st.subheader("🧠 Live Detection Feedback")

if node.last_label:
    st.write(f"**🧾 Detected Label:** {node.last_label}")
else:
    st.info("❗ No label received yet")

if node.last_coords:
    st.write(f"**📍 Coordinates:** (x={node.last_coords[0]:.1f}, y={node.last_coords[1]:.1f})")
else:
    st.info("📍 Waiting for coordinates...")

if node.last_image is not None:
    st.image(node.last_image, channels="BGR", caption="📸 YOLO Annotated View")
else:
    st.info("Waiting for YOLOv8 annotated image...")

