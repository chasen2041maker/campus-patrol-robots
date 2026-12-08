import time

import numpy as np
import rclpy
from rclpy.duration import Duration
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from sensor_msgs.msg import PointCloud2
from sensor_msgs_py import point_cloud2
from tf2_ros import Buffer, TransformException, TransformListener
from tf2_sensor_msgs.tf2_sensor_msgs import do_transform_cloud
from visualization_msgs.msg import MarkerArray

from patrol_basics.perception import cluster_points, remove_ground
from patrol_basics.tracking import MultiTracker
from patrol_msgs.msg import TrackedObject, TrackedObjectArray

from .markers import make_markers          # 见 02_ROS2快速入门 专题六


class TrackerNode(Node):
    def __init__(self):
        super().__init__('patrol_tracker')

        p = self.declare_parameter
        p('cloud_topic', '/points')
        p('fixed_frame', 'odom')
        p('base_frame', 'base_link')
        p('ground_z', -0.05)            # 在车身坐标系里，高于这个值才算非地面
        p('max_z', 2.2)                 # 高于这个值的点不要（天花板、树冠）
        p('max_range', 15.0)            # 只处理这个距离以内的点
        p('self_radius', 0.5)           # 这个半径内的点是车身自己，去掉
        p('eps', 0.35)
        p('min_samples', 8)
        p('min_size', 0.15)             # 框的边长范围，筛出像人的
        p('max_size', 1.2)
        p('gate', 1.0)
        p('max_misses', 8)

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.tracker = MultiTracker(
            gate_m=self.get_parameter('gate').value,
            max_misses=self.get_parameter('max_misses').value,
        )
        self.last_t = None

        self.sub = self.create_subscription(
            PointCloud2, self.get_parameter('cloud_topic').value,
            self.on_cloud, qos_profile_sensor_data)
        self.pub_tracks = self.create_publisher(TrackedObjectArray, 'tracks', 10)
        self.pub_markers = self.create_publisher(MarkerArray, 'track_markers', 10)

    def g(self, name):
        return self.get_parameter(name).value

    def lookup(self, target, source, stamp):
        try:
            return self.tf_buffer.lookup_transform(
                target, source, Time.from_msg(stamp), timeout=Duration(seconds=0.1))
        except TransformException as e:
            self.get_logger().warn(f'tf {source}->{target}: {e}', throttle_duration_sec=2.0)
            return None

    def on_cloud(self, msg):
        t_start = time.perf_counter()

        # 1. 转到车身坐标系：去地面、裁范围都在这里做，门槛的含义最直观
        tf_base = self.lookup(self.g('base_frame'), msg.header.frame_id, msg.header.stamp)
        if tf_base is None:
            return
        cloud_base = do_transform_cloud(msg, tf_base)
        pts = point_cloud2.read_points_numpy(
            cloud_base, field_names=('x', 'y', 'z'), skip_nans=True)
        pts = np.asarray(pts, dtype=np.float64).reshape(-1, 3)

        r = np.hypot(pts[:, 0], pts[:, 1])
        keep = (r > self.g('self_radius')) & (r < self.g('max_range')) & (pts[:, 2] < self.g('max_z'))
        pts = pts[keep]

        # 2. 去地面
        pts = remove_ground(pts, self.g('ground_z'))
        if isinstance(pts, tuple):          # 有的实现同时返回掩码
            pts = pts[0]

        # 3. 聚类，每堆算中心和大小，筛出像人的
        dets = []
        if len(pts) >= self.g('min_samples'):
            labels = cluster_points(pts, eps=self.g('eps'), min_samples=self.g('min_samples'))
            for k in set(labels.tolist()) - {-1}:
                c = pts[labels == k]
                lo, hi = c[:, :2].min(axis=0), c[:, :2].max(axis=0)
                size = hi - lo
                if self.g('min_size') <= size.max() <= self.g('max_size'):
                    dets.append((lo + hi) / 2.0)

        # 4. 把检测中心从车身坐标系转到固定坐标系
        tf_fixed = self.lookup(self.g('fixed_frame'), self.g('base_frame'), msg.header.stamp)
        if tf_fixed is None:
            return
        dets_fixed = self.to_fixed(np.array(dets).reshape(-1, 2), tf_fixed)

        # 5. 时间步长
        t = Time.from_msg(msg.header.stamp).nanoseconds * 1e-9
        dt = 0.1 if self.last_t is None else t - self.last_t
        self.last_t = t
        if dt <= 0.0 or dt > 1.0:
            self.get_logger().warn(f'时间间隔异常 {dt:.3f} 秒，重置跟踪器')
            self.tracker = MultiTracker(gate_m=self.g('gate'), max_misses=self.g('max_misses'))
            return

        # 6. 跟踪
        tracks = self.tracker.step(dets_fixed, dt)

        # 7. 发布
        out = TrackedObjectArray()
        out.header.stamp = msg.header.stamp
        out.header.frame_id = self.g('fixed_frame')
        for tr in tracks:
            o = TrackedObject()
            o.id = int(tr.id)
            o.position.x, o.position.y = float(tr.x), float(tr.y)
            o.velocity.x, o.velocity.y = float(tr.vx), float(tr.vy)
            o.misses = int(tr.misses)
            out.objects.append(o)
        self.pub_tracks.publish(out)
        self.pub_markers.publish(make_markers(out.header, tracks))

        ms = (time.perf_counter() - t_start) * 1000.0
        self.get_logger().info(
            f'{len(pts)} 点 {len(dets)} 检测 {len(tracks)} 目标 {ms:.0f} ms',
            throttle_duration_sec=1.0)

    @staticmethod
    def to_fixed(xy, tf):
        """二维点按变换平移加绕 z 轴旋转。"""
        if len(xy) == 0:
            return xy
        q = tf.transform.rotation
        yaw = 2.0 * np.arctan2(q.z, q.w)
        c, s = np.cos(yaw), np.sin(yaw)
        tx, ty = tf.transform.translation.x, tf.transform.translation.y
        return np.column_stack((tx + c * xy[:, 0] - s * xy[:, 1],
                                ty + s * xy[:, 0] + c * xy[:, 1]))


def main():
    rclpy.init()
    node = TrackerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
