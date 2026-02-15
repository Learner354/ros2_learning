#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist # This is the message type for velocity

class AutoDriverNode(Node):
    def __init__(self):
        # Name the node
        super().__init__('auto_driver') 
        
        # Create a Publisher. 
        # Topic: /turtle1/cmd_vel | Message Type: Twist | Queue size: 10
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        
        # Create a timer that runs our function every 0.5 seconds
        self.timer = self.create_timer(0.5, self.move_turtle)
        self.get_logger().info("Auto Driver Node has been started!")

    def move_turtle(self):
        # Create an empty message
        msg = Twist()
        
        # Set linear speed (forward) and angular speed (turning)
        msg.linear.x = 2.0  
        msg.angular.z = 1.0 
        
        # Publish the message to the topic!
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args) # Start ROS2 communication
    node = AutoDriverNode() # Create our node
    rclpy.spin(node) # Keep the node alive and looping
    rclpy.shutdown() # Clean up when we press Ctrl+C

if __name__ == '__main__':
    main()