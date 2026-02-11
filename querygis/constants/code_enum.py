"""System code enums"""

from enum import Enum


class SysCodeEnum(Enum):
    """System code enumeration"""
    # Success codes
    c_0000 = (0, "Success", "")
    
    # Error codes
    c_9999 = (9999, "System error", "")
    c_4000 = (4000, "Bad request", "")
    c_4001 = (4001, "Invalid parameters", "")
    c_5000 = (5000, "Internal server error", "")
    c_5001 = (5001, "Database error", "")
    
    @property
    def value(self):
        return self._value_
    
    @property
    def name(self):
        return self._name_
