from patrol_bringup.allocation import ROBOTS, evaluate, plan_random, plan_single, plan_terrain

POINTS = [
    {'name': 'a', 'x': 2.0, 'y': 0.5, 'rough': False},
    {'name': 'b', 'x': 1.0, 'y': -1.0, 'rough': True},
    {'name': 'c', 'x': -1.5, 'y': 0.5, 'rough': False},
    {'name': 'd', 'x': -1.0, 'y': -1.5, 'rough': False},
]


def all_names(plan):
    return sorted(p['name'] for route in plan.values() for p in route)


def test_every_point_assigned_once():
    for plan in (plan_single(ROBOTS, POINTS), plan_random(ROBOTS, POINTS), plan_terrain(ROBOTS, POINTS)):
        assert all_names(plan) == ['a', 'b', 'c', 'd']


def test_rough_points_never_go_to_wheel():
    for seed in range(10):
        plan = plan_random(ROBOTS, POINTS, seed=seed)
        assert all(not p['rough'] for p in plan['wheel'])
    assert all(not p['rough'] for p in plan_terrain(ROBOTS, POINTS)['wheel'])


def test_terrain_not_worse_than_single():
    single = evaluate(ROBOTS, plan_single(ROBOTS, POINTS))['finish']
    terrain = evaluate(ROBOTS, plan_terrain(ROBOTS, POINTS))['finish']
    assert terrain <= single
