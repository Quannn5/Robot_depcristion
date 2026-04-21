#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

class ArmKeyboardController(Node):
    def __init__(self):
        super().__init__('arm_keyboard_controller')
        # CẬP NHẬT TOPIC Ở ĐÂY: Chuyển từ 'arm_cmds' sang topic của ros2_control
        self.publisher_ = self.create_publisher(JointTrajectory, '/arm_controller/joint_trajectory', 10)
        self.get_logger().info('--- Node dieu khien canh tay (Ban phim) da san sang ---')

    def send_command(self, j1_rad, j2_rad):
        msg = JointTrajectory()
        msg.joint_names = ['arm1_joint', 'arm2_joint']
        
        point = JointTrajectoryPoint()
        # Chuyen doi sang so thuc
        point.positions = [float(j1_rad), float(j2_rad)]
        point.velocities = [0.1, 0.1] # Them van toc de canh tay khong bi "giat"
        point.time_from_start.sec = 2 # Di chuyen trong 2 giay
        
        msg.points.append(point)
        self.publisher_.publish(msg)
        self.get_logger().info(f'Gui lenh: J1={j1_rad}, J2={j2_rad}')

def main(args=None):
    rclpy.init(args=args)
    node = ArmKeyboardController()

    print("\n" + "="*40)
    print(" HUONG DAN DIEU KHIEN CANH TAY:")
    print(" - Nhap gia tri radian (-1.57 den 1.57)")
    print(" - Nhap 'q' de thoat")
    print("="*40)

    try:
        while rclpy.ok():
            try:
                v1 = input("Nhap goc Joint 1 (rad): ")
                if v1.lower() == 'q': break
                
                v2 = input("Nhap goc Joint 2 (rad): ")
                if v2.lower() == 'q': break
                
                # Kiểm tra an toàn trước khi gửi
                f_v1, f_v2 = float(v1), float(v2)
                if not (-1.57 <= f_v1 <= 1.57) or not (-1.57 <= f_v2 <= 1.57):
                    print("!! CẢNH BÁO: Góc nhập vào vượt quá giới hạn cho phép (-1.57 đến 1.57) !!")
                    continue

                node.send_command(f_v1, f_v2)
            except ValueError:
                print("!! LOI: Vui long chi nhap so hoac 'q' de thoat !!")
            
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
