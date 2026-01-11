"""Base model with common functionality."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class BaseModel:
    """Base class for all models."""
    id: Optional[int] = None
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    
    def save(self):
        """Save the model to database."""
        self.updated_at = datetime.now()
        # Database logic would go here
        return self
    
    def delete(self):
        """Delete the model from database."""
        # Database logic would go here
        pass
