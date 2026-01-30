"""
Security utilities for Blender MCP server.
Implements input validation, path sanitization, and security checks per ai-coding-security-policy.md
"""
import re
import os
from pathlib import Path
from typing import List, Optional


class SecurityError(Exception):
    """Security-related error"""
    pass


def sanitize_object_name(name: str) -> str:
    """
    Sanitize object names to prevent injection attacks.
    
    Args:
        name: Object name to sanitize
        
    Returns:
        Sanitized object name
        
    Raises:
        SecurityError: If name contains dangerous patterns
    """
    if not name:
        raise SecurityError("Object name cannot be empty")
    
    # Remove dangerous patterns
    dangerous_patterns = ["..", "/", "\\", "~", "${", "`", "|", ";", "&", "$"]
    for pattern in dangerous_patterns:
        if pattern in name:
            raise SecurityError(f"Dangerous pattern in object name: {pattern}")
    
    # Allow only alphanumeric, underscore, hyphen, and spaces
    if not re.match(r'^[a-zA-Z0-9_\- ]+$', name):
        raise SecurityError(f"Invalid characters in object name: {name}")
    
    return name.strip()


def sanitize_file_path(path: str, allowed_base: Optional[Path] = None) -> Path:
    """
    Sanitize file paths to prevent path traversal attacks.
    
    Args:
        path: File path to sanitize
        allowed_base: Optional base directory to restrict paths to
        
    Returns:
        Sanitized Path object
        
    Raises:
        SecurityError: If path contains dangerous patterns or is outside allowed_base
    """
    if not path:
        raise SecurityError("File path cannot be empty")
    
    # Remove dangerous patterns
    dangerous_patterns = ["../", "~/", "${", "`", "|", ";", "&"]
    for pattern in dangerous_patterns:
        if pattern in path:
            raise SecurityError(f"Dangerous pattern in path: {pattern}")
    
    # Resolve and validate
    try:
        resolved = Path(path).resolve()
    except (OSError, ValueError) as e:
        raise SecurityError(f"Invalid path: {str(e)}")
    
    # If allowed_base is specified, ensure path is within it
    if allowed_base:
        allowed_base_resolved = Path(allowed_base).resolve()
        # Check if path is within allowed_base (Python 3.9+ has is_relative_to)
        try:
            # Try Python 3.9+ method first
            if hasattr(resolved, 'is_relative_to'):
                if not resolved.is_relative_to(allowed_base_resolved):
                    raise SecurityError(
                        f"Path outside allowed directory: {resolved} "
                        f"(allowed: {allowed_base_resolved})"
                    )
            else:
                # Python < 3.9 compatibility: use relative_to and check for ValueError
                try:
                    resolved.relative_to(allowed_base_resolved)
                except ValueError:
                    raise SecurityError(
                        f"Path outside allowed directory: {resolved} "
                        f"(allowed: {allowed_base_resolved})"
                    )
        except (AttributeError, ValueError) as e:
            # Fallback: check if commonpath matches
            try:
                common = os.path.commonpath([str(resolved), str(allowed_base_resolved)])
                if common != str(allowed_base_resolved):
                    raise SecurityError(
                        f"Path outside allowed directory: {resolved} "
                        f"(allowed: {allowed_base_resolved})"
                    )
            except (ValueError, OSError):
                raise SecurityError(
                    f"Path outside allowed directory: {resolved} "
                    f"(allowed: {allowed_base_resolved})"
                )
    
    return resolved


def validate_location(location: Optional[List[float]]) -> List[float]:
    """
    Validate 3D location coordinates.
    
    Args:
        location: List of [x, y, z] coordinates
        
    Returns:
        Validated location list
        
    Raises:
        SecurityError: If location is invalid
    """
    if location is None:
        return [0.0, 0.0, 0.0]
    
    if not isinstance(location, list):
        raise SecurityError("Location must be a list")
    
    if len(location) != 3:
        raise SecurityError("Location must have exactly 3 elements [x, y, z]")
    
    for coord in location:
        if not isinstance(coord, (int, float)):
            raise SecurityError("Location coordinates must be numbers")
        # Prevent extremely large values that could cause issues
        if abs(coord) > 1e6:
            raise SecurityError(f"Location coordinate too large: {coord}")
    
    return [float(coord) for coord in location]


def validate_rotation(rotation: Optional[List[float]]) -> List[float]:
    """
    Validate rotation values (in radians).
    
    Args:
        rotation: List of [x, y, z] rotation values
        
    Returns:
        Validated rotation list
        
    Raises:
        SecurityError: If rotation is invalid
    """
    if rotation is None:
        return [0.0, 0.0, 0.0]
    
    if not isinstance(rotation, list):
        raise SecurityError("Rotation must be a list")
    
    if len(rotation) != 3:
        raise SecurityError("Rotation must have exactly 3 elements [x, y, z]")
    
    for rot in rotation:
        if not isinstance(rot, (int, float)):
            raise SecurityError("Rotation values must be numbers")
        # Normalize to reasonable range (allow multiple rotations)
        if abs(rot) > 1e3:
            raise SecurityError(f"Rotation value too large: {rot}")
    
    return [float(rot) for rot in rotation]


def validate_scale(scale: Optional[List[float]]) -> List[float]:
    """
    Validate scale values.
    
    Args:
        scale: List of [x, y, z] scale factors
        
    Returns:
        Validated scale list
        
    Raises:
        SecurityError: If scale is invalid
    """
    if scale is None:
        return [1.0, 1.0, 1.0]
    
    if not isinstance(scale, list):
        raise SecurityError("Scale must be a list")
    
    if len(scale) != 3:
        raise SecurityError("Scale must have exactly 3 elements [x, y, z]")
    
    for s in scale:
        if not isinstance(s, (int, float)):
            raise SecurityError("Scale values must be numbers")
        # Prevent zero or negative scale (could cause issues)
        if s <= 0:
            raise SecurityError(f"Scale must be positive: {s}")
        # Prevent extremely large scale
        if s > 1e6:
            raise SecurityError(f"Scale too large: {s}")
    
    return [float(s) for s in scale]


def sanitize_search_text(search_text: str) -> str:
    """
    Sanitize search text to prevent injection attacks.
    
    Args:
        search_text: Search query text
        
    Returns:
        Sanitized search text
        
    Raises:
        SecurityError: If search text contains dangerous patterns
    """
    if not search_text:
        raise SecurityError("Search text cannot be empty")
    
    # Limit length to prevent DoS
    if len(search_text) > 1000:
        raise SecurityError("Search text too long (max 1000 characters)")
    
    # Remove control characters
    sanitized = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', search_text)
    
    return sanitized.strip()


def validate_object_type(obj_type: str) -> str:
    """
    Validate object type against allowlist.
    
    Args:
        obj_type: Object type string
        
    Returns:
        Validated object type (uppercase)
        
    Raises:
        SecurityError: If object type is not allowed
    """
    allowed_types = {
        "CUBE", "SPHERE", "CYLINDER", "PLANE", "CONE", "TORUS",
        "EMPTY", "CAMERA", "LIGHT"
    }
    
    obj_type_upper = obj_type.upper()
    if obj_type_upper not in allowed_types:
        raise SecurityError(
            f"Invalid object type: {obj_type}. "
            f"Allowed types: {', '.join(sorted(allowed_types))}"
        )
    
    return obj_type_upper

