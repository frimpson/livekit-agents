import logging
from typing import Tuple

logger = logging.getLogger("room-utils")

def parse_room_name(room_name: str) -> Tuple[str, str, str, str]:
    """
    Parse room name to extract course_id, lesson_id, user_id, and language_type.
    Room name format: {courseId}-{lessonId}-{userId}-{languageType}-{timestamp}
    
    Args:
        room_name: The room name string in format {courseId}-{lessonId}-{userId}-{languageType}-{timestamp}
        
    Returns:
        Tuple containing (course_id, lesson_id, user_id, language_type)
        
    Raises:
        ValueError: If the room name format is invalid
    """
    try:
        parts = room_name.split('-')
        if len(parts) < 5:
            raise ValueError("Invalid room name format")
        course_id = parts[0]
        lesson_id = parts[1]
        user_id = parts[2]
        language_type = parts[3]
        return course_id, lesson_id, user_id, language_type
    except Exception as e:
        logger.error(f"Failed to parse room name: {room_name}. Error: {str(e)}")
        raise ValueError(f"Invalid room name format: {room_name}") 