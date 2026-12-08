import numpy as np
from sensor_msgs.msg import PointCloud2
from sensor_msgs_py import point_cloud2


def cloud_to_xyz(msg: PointCloud2) -> np.ndarray:
    """返回形状 (N, 3) 的数组。"""
    pts = point_cloud2.read_points_numpy(msg, field_names=('x', 'y', 'z'), skip_nans=True)
    return np.asarray(pts, dtype=np.float64).reshape(-1, 3)
