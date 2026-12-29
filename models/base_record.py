from abc import ABC, abstractmethod
from datetime import datetime


class BaseRecord(ABC):
    """Abstract base class for records stored in the application."""

    def __init__(self, record_id=None, created_at=None):
        self._record_id = record_id
        self._created_at = created_at or datetime.now()

    @property
    def record_id(self):
        return self._record_id

    @record_id.setter
    def record_id(self, value):
        self._record_id = value

    @property
    def created_at(self):
        return self._created_at

    @abstractmethod
    def validate(self):
        """Validate record fields before saving."""
        pass

    @abstractmethod
    def to_dict(self):
        """Convert the record into a dictionary."""
        pass
