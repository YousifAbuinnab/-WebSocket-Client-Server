#!/usr/bin/env python3
"""
Calculator Operations Module

This module contains the Calculator class that performs mathematical operations.
"""

import logging
from typing import Union

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class Calculator:
    """
    Calculator class for performing mathematical operations.
    """
    
    def add_numbers(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Add two numbers together.
        
        Args:
            a: First number to add
            b: Second number to add
            
        Returns:
            The sum of a and b
            
        Raises:
            TypeError: If inputs are not numbers
        """
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both arguments must be numbers")
        
        result = a + b
        logger.info(f"Calculated: {a} + {b} = {result}")
        return result