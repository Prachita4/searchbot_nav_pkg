----- BEGIN README.md -----
# SearchBot Nav Package

ROS 2 (Humble) ament-python package with a Streamlit UI to search for an object label and navigate to it.

## Project Layout
```
searchbot_nav_pkg/
├─ package.xml
├─ setup.py
├─ setup.cfg
├─ resource/
│  └─ searchbot_nav_pkg
├─ searchbot_nav_pkg/
│  ├─ __init__.py
│  └─ search_controller_node.py
├─ streamlit_ui.py
└─ test/
```

## Requirements
- ROS 2 Humble (Linux)
- Python 3.10+
- Streamlit for the UI (`pip install streamlit`)

## Build (from your ROS 2 workspace)
```bash
cd ~/ros2_ws
colcon build --packages-select searchbot_nav_pkg
source install/setup.bash
```

## Run the ROS node
```bash
ros2 run searchbot_nav_pkg search_controller_node
```

## Run the Streamlit UI
```bash
cd ~/ros2_ws/src/searchbot_nav_pkg
streamlit run streamlit_ui.py
```
----- END README.md -----

