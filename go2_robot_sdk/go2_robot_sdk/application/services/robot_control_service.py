# Copyright (c) 2024, RoboVerse community
# SPDX-License-Identifier: BSD-3-Clause

import json
import logging


from ...domain.interfaces import IRobotController
from ..utils.command_generator import gen_mov_command
from ...domain.constants import RTC_TOPIC


logger = logging.getLogger(__name__)


class RobotControlService:
    """Service for robot control"""

    def __init__(self, controller: IRobotController):
        self.controller = controller

    def handle_cmd_vel(self, x: float, y: float, z: float, robot_id: str, obstacle_avoidance: bool = False) -> None:
        """Process movement command"""
        try:
            if x != 0.0 or y != 0.0 or z != 0.0:
                _ = gen_mov_command(
                    round(x, 2), 
                    round(y, 2), 
                    round(z, 2), 
                    obstacle_avoidance
                )
                self.controller.send_movement_command(robot_id, x, y, z)
        except Exception as e:
            logger.error(f"Error handling cmd_vel: {e}")

    def handle_webrtc_request(self, api_id: int, parameter_str: str, topic: str, msg_id: str, robot_id: str) -> None:
        """Process WebRTC request"""
        try:
            parameter = "" if parameter_str == "" else json.loads(parameter_str)
            self.controller.send_webrtc_request(robot_id, api_id, parameter, topic)
            logger.info(f"WebRTC request sent to robot {robot_id}")
        except ValueError as e:
            logger.error(f"Invalid JSON in WebRTC request: {e}")
        except Exception as e:
            logger.error(f"Error handling WebRTC request: {e}")

    def handle_joy_command(self, joy_buttons: list, robot_id: str) -> None:
        """Process joystick commands"""
        try:
            if joy_buttons and len(joy_buttons) > 1:
                if joy_buttons[12]:  # Stand down
                    self.controller.send_stand_down_command(robot_id)
                    logger.info(f"Stand down command sent to robot {robot_id}")
                
                elif joy_buttons[11]:  # Stand up
                    self.controller.send_stand_up_command(robot_id)
                    logger.info(f"Stand up command sent to robot {robot_id}")

                elif joy_buttons[13]: # Sit
                    self.controller.send_sit_command(robot_id)
                    logger.info(f"Sit command sent to robot {robot_id}")      

                elif joy_buttons[1]: # Hello
                    self.controller.hello_command(robot_id)
                    logger.info(f"Hello command sent to robot {robot_id}") 

                elif joy_buttons[2]: # Stretch
                    self.controller.stretch_command(robot_id)
                    logger.info(f"Stretch command sent to robot {robot_id}")
     
                elif joy_buttons[3]: # Dance 1
                    self.controller.dance_1_command(robot_id)
                    logger.info(f"Dance 1 command sent to robot {robot_id}")     

                elif joy_buttons[0]: # Dance 2
                    self.controller.dance_2_command(robot_id)
                    logger.info(f"Dance 2 command sent to robot {robot_id}") 
    
                elif joy_buttons[4]: # Front Jump
                    self.controller.front_jump_command(robot_id)
                    logger.info(f"Front Jump command sent to robot {robot_id}") 

                elif joy_buttons[6]: # Front Pounce
                    self.controller.front_pounce_command(robot_id)
                    logger.info(f"Front Pounce command sent to robot {robot_id}") 

                elif joy_buttons[15]: # Stop Move
                    self.controller.stop_move_command(robot_id)
                    logger.info(f"Stop move command sent to robot {robot_id}")                                   

        except Exception as e:
            logger.error(f"Error handling joy command: {e}")

    def set_obstacle_avoidance(self, enabled: bool, robot_id: str) -> None:
        """Set obstacle avoidance mode"""
        try:
            self.controller.send_webrtc_request(
                robot_id, 
                1004, 
                {"is_remote_commands_from_api": enabled},
                RTC_TOPIC['OBSTACLES_AVOID']
            )
            logger.info(f"Obstacle avoidance set to {enabled} for robot {robot_id}")
        except Exception as e:
            logger.error(f"Error setting obstacle avoidance: {e}") 