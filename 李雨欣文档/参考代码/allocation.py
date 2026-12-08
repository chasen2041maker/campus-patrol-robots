import csv
import math
import random

# 两台机器人。start 是出发位置，speed 是平均速度（米每秒）
ROBOTS = [
    {'name': 'wheel', 'start': (0.0, 0.5), 'speed': 0.20, 'can_rough': False},
    {'name': 'track', 'start': (0.0, -0.5), 'speed': 0.10, 'can_rough': True},
]

def load_points(path):
    points = []
    with open(path, 'r', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            points.append({
                'name': row['name'],
                'x': float(row['x']),
                'y': float(row['y']),
                'rough': row['rough'] == '1',
            })
    return points

def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def order_nearest(start, points):
    """给一串点排访问顺序：每次去离当前位置最近的那个。"""
    left = list(points)
    route = []
    pos = start
    while left:
        nxt = min(left, key=lambda p: dist(pos, (p['x'], p['y'])))
        left.remove(nxt)
        route.append(nxt)
        pos = (nxt['x'], nxt['y'])
    return route


def route_time(robot, route):
    """估计这台机器人走完这条路线要多少秒（直线距离除以速度）。"""
    pos = robot['start']
    total = 0.0
    for p in route:
        total += dist(pos, (p['x'], p['y']))
        pos = (p['x'], p['y'])
    return total / robot['speed']

def plan_single(robots, points):
    track = [r for r in robots if r['can_rough']][0]
    plan = {r['name']: [] for r in robots}
    plan[track['name']] = order_nearest(track['start'], points)
    return plan

def plan_random(robots, points, seed=0):
    rng = random.Random(seed)
    groups = {r['name']: [] for r in robots}
    for p in points:
        able = [r for r in robots if r['can_rough'] or not p['rough']]
        groups[rng.choice(able)['name']].append(p)
    return {r['name']: order_nearest(r['start'], groups[r['name']]) for r in robots}

def plan_terrain(robots, points):
    groups = {r['name']: [] for r in robots}

    # 第一步：难走的点只能给能去的车
    for p in points:
        if p['rough']:
            able = [r for r in robots if r['can_rough']]
            groups[able[0]['name']].append(p)

    # 第二步：其余的点，谁接了之后整体完成得更早就给谁
    easy = [p for p in points if not p['rough']]
    for p in easy:
        best_name = None
        best_finish = float('inf')
        for r in robots:
            trial = {name: list(g) for name, g in groups.items()}
            trial[r['name']].append(p)
            finish = max(
                route_time(rb, order_nearest(rb['start'], trial[rb['name']]))
                for rb in robots
            )
            if finish < best_finish:
                best_finish = finish
                best_name = r['name']
        groups[best_name].append(p)

    return {r['name']: order_nearest(r['start'], groups[r['name']]) for r in robots}

def evaluate(robots, plan):
    times = {r['name']: route_time(r, plan[r['name']]) for r in robots}
    return {
        'finish': max(times.values()),      # 完成时间：最慢的那台
        'times': times,
        'counts': {name: len(route) for name, route in plan.items()},
    }

def save_plan(plan, prefix):
    for robot_name, route in plan.items():
        with open(f'{prefix}_{robot_name}.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f)
            w.writerow(['name', 'x', 'y', 'rough'])
            for p in route:
                w.writerow([p['name'], p['x'], p['y'], int(p['rough'])])

def main():
    import sys
    points = load_points(sys.argv[1])
    plans = {
        'single': plan_single(ROBOTS, points),
        'random': plan_random(ROBOTS, points, seed=1),
        'terrain': plan_terrain(ROBOTS, points),
    }
    for name, plan in plans.items():
        e = evaluate(ROBOTS, plan)
        print(f'{name:8s} 预计完成 {e["finish"]:6.1f} 秒  各车点数 {e["counts"]}')
        for robot_name, route in plan.items():
            print(f'    {robot_name}: {[p["name"] for p in route]}')


if __name__ == '__main__':
    main()
