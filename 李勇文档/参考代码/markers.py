from visualization_msgs.msg import Marker, MarkerArray


def make_markers(header, tracks):
    arr = MarkerArray()

    clear = Marker()
    clear.header = header
    clear.action = Marker.DELETEALL       # 先清掉上一帧的，免得留下残影
    arr.markers.append(clear)

    for t in tracks:
        box = Marker()
        box.header = header
        box.ns = 'box'
        box.id = int(t.id)
        box.type = Marker.CUBE
        box.pose.position.x = float(t.x)
        box.pose.position.y = float(t.y)
        box.pose.position.z = 0.9
        box.pose.orientation.w = 1.0
        box.scale.x, box.scale.y, box.scale.z = 0.6, 0.6, 1.8
        box.color.r, box.color.g, box.color.b, box.color.a = 0.1, 0.8, 0.2, 0.5
        arr.markers.append(box)

        text = Marker()
        text.header = header
        text.ns = 'id'
        text.id = int(t.id)
        text.type = Marker.TEXT_VIEW_FACING
        text.pose.position.x = float(t.x)
        text.pose.position.y = float(t.y)
        text.pose.position.z = 2.1
        text.pose.orientation.w = 1.0
        text.scale.z = 0.4
        text.color.r = text.color.g = text.color.b = text.color.a = 1.0
        text.text = str(t.id)
        arr.markers.append(text)
    return arr
