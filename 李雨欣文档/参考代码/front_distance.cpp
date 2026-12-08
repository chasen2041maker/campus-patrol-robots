#include <algorithm>
#include <cmath>
#include <limits>
#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "sensor_msgs/msg/laser_scan.hpp"

class FrontDistance : public rclcpp::Node {
public:
    FrontDistance() : Node("front_distance_cpp") {
        sub_ = create_subscription<sensor_msgs::msg::LaserScan>(
            "/scan", rclcpp::SensorDataQoS(),
            [this](sensor_msgs::msg::LaserScan::SharedPtr msg) { on_scan(*msg); });
    }

private:
    void on_scan(const sensor_msgs::msg::LaserScan& msg) {
        double nearest = std::numeric_limits<double>::infinity();
        const int n = static_cast<int>(msg.ranges.size());
        for (int i = 0; i < n; i++) {
            if (i >= 15 && i < n - 15) continue;          // 只看正前方左右各 15 度
            const double r = msg.ranges[i];
            if (std::isfinite(r) && r > msg.range_min) {
                nearest = std::min(nearest, r);
            }
        }
        count_++;
        if (count_ % 5 == 0) {
            RCLCPP_INFO(get_logger(), "front nearest: %.2f m", nearest);
        }
    }

    rclcpp::Subscription<sensor_msgs::msg::LaserScan>::SharedPtr sub_;
    int count_ = 0;
};

int main(int argc, char** argv) {
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<FrontDistance>());
    rclcpp::shutdown();
    return 0;
}
