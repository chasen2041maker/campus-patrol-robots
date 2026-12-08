import csv
import math
import sys
import time

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def make_pose(nav, x, y, yaw=0.0):
    """把 x、y、朝向 变成导航要的位姿消息。"""
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = nav.get_clock().now().to_msg()
    pose.pose.position.x = float(x)
    pose.pose.position.y = float(y)
    pose.pose.orientation.z = math.sin(yaw / 2.0)
    pose.pose.orientation.w = math.cos(yaw / 2.0)
    return pose


def load_points(path):
    points = []
    with open(path, 'r', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            points.append((row['name'], float(row['x']), float(row['y'])))
    return points


def main():
    if len(sys.argv) < 6:
        print('用法: patrol 巡检点.csv 结果.csv 出生x 出生y 出生朝向')
        return

    points = load_points(sys.argv[1])
    init_x, init_y, init_yaw = float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])

    rclpy.init()
    nav = BasicNavigator()
    nav.setInitialPose(make_pose(nav, init_x, init_y, init_yaw))
    nav.waitUntilNav2Active()

    results = []
    start_all = time.time()
    for name, x, y in points:
        print(f'去 {name} ({x}, {y})')
        t0 = time.time()
        nav.goToPose(make_pose(nav, x, y))
        while not nav.isTaskComplete():
            pass
        ok = nav.getResult() == TaskResult.SUCCEEDED
        dt = time.time() - t0
        print(f'  {"到达" if ok else "失败"}，用时 {dt:.1f} 秒')
        results.append((name, int(ok), round(dt, 1)))

    total = time.time() - start_all
    done = sum(r[1] for r in results)
    print(f'完成 {done}/{len(results)} 个点，总用时 {total:.1f} 秒')

    with open(sys.argv[2], 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['name', 'success', 'seconds'])
        w.writerows(results)

    nav.lifecycleShutdown()
    rclpy.shutdown()
