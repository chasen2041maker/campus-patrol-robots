from bag_io import read_bag
import math
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq


def yaw_from_quat(q):
    return 2.0 * math.atan2(q.z, q.w)


def extract(bag_path, out_dir, odom_topic='/odom', tracks_topic='/tracks'):
    pose, tracks = [], []
    t0 = None
    for topic, msg, t_ns in read_bag(bag_path, topics=[odom_topic, tracks_topic]):
        if t0 is None:
            t0 = t_ns
        t = (t_ns - t0) * 1e-9
        if topic == odom_topic:
            p, tw = msg.pose.pose, msg.twist.twist
            pose.append({'t': t, 't_ns': t_ns, 'x': p.position.x, 'y': p.position.y,
                         'yaw': yaw_from_quat(p.orientation),
                         'v': tw.linear.x, 'w': tw.angular.z})
        elif topic == tracks_topic:
            for o in msg.objects:
                tracks.append({'t': t, 't_ns': t_ns, 'id': o.id,
                               'x': o.position.x, 'y': o.position.y,
                               'vx': o.velocity.x, 'vy': o.velocity.y,
                               'misses': o.misses})
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pq.write_table(pa.Table.from_pylist(pose), out / 'pose.parquet')
    pq.write_table(pa.Table.from_pylist(tracks), out / 'tracks.parquet')
