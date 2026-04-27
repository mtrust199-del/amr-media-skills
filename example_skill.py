#!/usr/bin/env python
"""
example_skill.py – Example skill for AMR Media Project.

This module demonstrates a simple skill that can be harvested by skill_harvester.py.
It runs sequentially (low-resource) and can be extended with any logic.
"""

import os
import logging

logger = logging.getLogger("ExampleSkill")

def run():
    """Main entry point for this skill."""
    logger.info("Example Skill started (low-resource mode)")
    # Add your skill logic here
    print("Example skill executed successfully!")
    logger.info("Example Skill completed")

if __name__ == "__main__":
    run()
