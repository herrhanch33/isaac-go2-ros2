import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy
from nav_msgs.msg import Odometry
from geometry_msgs.msg import PoseStamped, Twist, TransformStamped
from sensor_msgs.msg import PointCloud2, Image
from tf2_ros import TransformBroadcaster
import numpy as np
from cv_bridge import CvBridge
import go2.go2_ctrl as go2_ctrl
import isaaclab_ros.messages as messages
from isaaclab.managers.ros import RosManager
from isaaclab.utils.math import convert_quat

# QoS profile for sensor data
SENSOR_QOS_PROFILE = QoSProfile(
    reliability=QoSReliabilityPolicy.RELIABLE,
    history=QoSHistoryPolicy.KEEP_LAST,
    depth=10,
)

class RobotDataManager(Node):
    def __init__(self, env, cfg):
        super().__init__("robot_data_manager")
        self.env = env
        self.cfg = cfg
        self.num_envs = env.unwrapped.scene.num_envs
        self.ros_manager = RosManager(
            self.get_namespace(), self.get_clock()
        )
        self.bridge = CvBridge()

        # ROS2 Broadcaster
        self.broadcaster= TransformBroadcaster(self)

        # ROS2 publishers
        self.odom_pub = self.ros_manager.create_publisher(
            self.cfg.ros.odom_topic, Odometry, qos_profile=SENSOR_QOS_PROFILE
        )
        self.pose_pub = self.ros_manager.create_publisher(
            self.cfg.ros.pose_topic, PoseStamped, qos_profile=SENSOR_QOS_PROFILE
        )
        self.lidar_pub = self.ros_manager.create_publisher(
            self.cfg.ros.lidar_topic, PointCloud2, qos_profile=SENSOR_QOS_PROFILE
        )
        self.color_img_pub = self.ros_manager.create_publisher(
            self.cfg.ros.color_image_topic, Image, qos_profile=SENSOR_QOS_PROFILE
        )
        self.depth_img_pub = self.ros_manager.create_publisher(
            self.cfg.ros.depth_image_topic, Image, qos_profile=SENSOR_QOS_PROFILE
        )
        self.semantic_seg_img_pub = self.ros_manager.create_publisher(
            self.cfg.ros.semantic_segmentation_topic, Image, qos_profile=SENSOR_QOS_PROFILE
        )

        # ROS2 subscribers
        self.cmd_vel_sub = self.ros_manager.create_subscription(
            self.cfg.ros.cmd_vel_topic, Twist, self.cmd_vel_callback, qos_profile=SENSOR_QOS_PROFILE
        )
        
        # Timer
        self.create_timer(self.cfg.freq, self.publish_data)

    def cmd_vel_callback(self, msg):
        go2_ctrl.base_vel_cmd_input[0][0] = msg.linear.x
        go2_ctrl.base_vel_cmd_input[0][1] = msg.linear.y
        go2_ctrl.base_vel_cmd_input[0][2] = msg.angular.z

    def publish_data(self):
        # Odometry and pose
        robot_data = self.env.unwrapped.scene["unitree_go2"].data
        base_pos = robot_data.root_state_w[:, :3]
        base_rot = robot_data.root_state_w[:, 3:7]
        base_lin_vel_b = robot_data.root_lin_vel_b
        base_ang_vel_b = robot_data.root_ang_vel_b

        for i in range(self.num_envs):
            odom_msg = messages.create_odometry_msg(
                self.get_clock().now().to_msg(),
                "map",
                f"unitree_go2_{i}/base_link",
                base_pos[i],
                convert_quat(base_rot[i], to="wxyz"),
                base_lin_vel_b[i],
                base_ang_vel_b[i],
            )
            self.odom_pub.publish(odom_msg)

            pose_msg = messages.create_pose_stamped_msg(
                self.get_clock().now().to_msg(),
                "map",
                base_pos[i],
                convert_quat(base_rot[i], to="wxyz"),
            )
            self.pose_pub.publish(pose_msg)

            map_base_trans = TransformStamped()
            map_base_trans.header.stamp = self.get_clock().now().to_msg()
            map_base_trans.header.frame_id = "map"
            map_base_trans.child_frame_id = f"unitree_go2_{i}/base_link"
            map_base_trans.transform.translation.x = base_pos[i, 0].item()
            map_base_trans.transform.translation.y = base_pos[i, 1].item()
            map_base_trans.transform.translation.z = base_pos[i, 2].item()
            map_base_trans.transform.rotation.x = base_rot[i, 1].item()
            map_base_trans.transform.rotation.y = base_rot[i, 2].item()
            map_base_trans.transform.rotation.z = base_rot[i, 3].item()
            map_base_trans.transform.rotation.w = base_rot[i, 0].item()
            self.broadcaster.sendTransform(map_base_trans)

        # Lidar
        if self.cfg.sensor.enable_lidar:
            lidar_data = self.env.unwrapped.scene["lidar"].data
            point_cloud_msg = messages.create_point_cloud_msg(
                self.get_clock().now().to_msg(),
                f"unitree_go2_0/lidar_frame",
                lidar_data["point_cloud"][0],
            )
            self.lidar_pub.publish(point_cloud_msg)

        # Camera
        if self.cfg.sensor.enable_camera:
            camera_data = self.env.unwrapped.scene["front_camera"].data
            if self.cfg.sensor.color_image:
                color_img_msg = self.bridge.cv2_to_imgmsg(
                    camera_data["rgb"][0].cpu().numpy(), "rgb8"
                )
                self.color_img_pub.publish(color_img_msg)
            if self.cfg.sensor.depth_image:
                depth_img_msg = self.bridge.cv2_to_imgmsg(
                    camera_data["distance_to_image_plane"][0].cpu().numpy()
                )
                self.depth_img_pub.publish(depth_img_msg)
            if self.cfg.sensor.semantic_segmentation:
                semantic_seg_img_msg = self.bridge.cv2_to_imgmsg(
                    camera_data["semantic_segmentation"][0].cpu().numpy()
                )
                self.semantic_seg_img_pub.publish(semantic_seg_img_msg)
