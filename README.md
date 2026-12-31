# XTrainer FT 双臂描述包

整机入口为 `urdf/xtrainer.urdf`。文件是静态 URDF，网格由包内的 `package://xtrainer_ft_description/meshes/...` 提供，无需原厂包或 xacro。

## ROS 2 使用方法

在已加载 ROS 2 环境的 Linux 终端中，从本包目录执行以下命令。只复制本包，避免同时扫描上级目录中的原始工程。

```bash
mkdir -p ~/xtrainer_ws/src
cp -r "$PWD" ~/xtrainer_ws/src/xtrainer_ft_description
cd ~/xtrainer_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install --packages-select xtrainer_ft_description
source install/setup.bash
ros2 launch xtrainer_ft_description display.launch.py
```

加上 `gui:=false` 可关闭关节滑块并持续发布静态展示姿态。再加 `rviz:=false` 可无界面运行。已有真实关节状态发布器时，请单独使用 robot_state_publisher 加载 URDF，避免重复发布 /joint_states。

## 坐标和关节

- world 与 base_link 重合。额外的固定根节点用于保留整机基座惯量。左右臂安装位姿、foam_link、力传感器、夹爪、tcp、tip 均沿用 SolidWorks 整机导出值。夹爪为固定组件。
- 左右前缀分别为 left_、right_。每侧从 base_link（带侧别前缀）经过 joint_1 至 joint_6 到 link_6。保留整机两端的网格及惯量。中间 link_1 至 link_5 和六个转动关节来自 Nova 2。未引入单臂 world、dummy_link、Gazebo 或 ros2_control 配置。
- config/display.yaml 中的角度单位为弧度。通过逆运动学拟合原整机的两条固定 joint_6 变换，选取左右肘部近似对称的一组解。末端位姿无法唯一确定真实肘部姿态。该配置只用于显示，URDF 零位和限位沿用原厂定义。未验证实机控制或碰撞安全性。
- ![image-20261231191241457](./README.assets/image-20261231191241457.png)
- ![image-20261231191304850](./README.assets/image-20261231191304850.png)
