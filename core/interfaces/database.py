"""
Database interfaces for cross-app communication.

This module defines interfaces for database operations that can be used
across different apps, reducing direct dependencies between them.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional, Union


class DatabaseConfigInterface(ABC):
    """
    Interface for database configuration operations.
    """
    
    @abstractmethod
    def get_config(self, identifier: Union[int, str]) -> Dict[str, Any]:
        """
        Get database configuration for the given identifier.
        
        Args:
            identifier: The identifier for the database configuration
            
        Returns:
            A dictionary with database configuration parameters
        """
        pass
    
    @abstractmethod
    def get_all_configs(self) -> Dict[str, Dict[str, Any]]:
        """
        Get all database configurations.
        
        Returns:
            A dictionary of database configurations keyed by alias
        """
        pass


class DatabaseConnectionInterface(ABC):
    """
    Interface for database connection operations.
    """
    
    @abstractmethod
    def get_connection(self, identifier: Union[int, str]) -> Any:
        """
        Get a database connection for the given identifier.
        
        Args:
            identifier: The identifier for the database connection
            
        Returns:
            A database connection object
        """
        pass
    
    @abstractmethod
    def close_connection(self, identifier: Union[int, str]) -> None:
        """
        Close a database connection for the given identifier.
        
        Args:
            identifier: The identifier for the database connection
        """
        pass
    
    @abstractmethod
    def close_all_connections(self) -> None:
        """
        Close all database connections.
        """
        pass