import logging
import time
from typing import Callable, Dict, Any, List, Optional
from functools import wraps

# Set up logging
logger = logging.getLogger("ToolRegistry")
logger.setLevel(logging.INFO)
# Need to add handler to see output, or rely on root logger
if not logger.handlers:
    # Console handler
    ch = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    ch.setFormatter(formatter)
    logger.addHandler(ch)
    
    # File handler for robust monitoring
    try:
        import os
        os.makedirs("logs", exist_ok=True)
        fh = logging.FileHandler("logs/agent.log")
        fh.setFormatter(formatter)
        logger.addHandler(fh)
    except Exception as e:
        pass

class ToolRegistry:
    def __init__(self):
        self._tools: Dict[str, Callable] = {}
        self._cache: Dict[str, Any] = {}

    def register(self, name: str = None, retries: int = 2, delay: float = 1.0):
        """Decorator to register a tool with retry and logging logic."""
        def decorator(func: Callable):
            tool_name = name or func.__name__
            
            @wraps(func)
            def wrapper(*args, **kwargs):
                logger.info(f"Executing tool '{tool_name}' with args={args} kwargs={kwargs}")
                
                last_exception = None
                for attempt in range(retries + 1):
                    try:
                        start_time = time.time()
                        result = func(*args, **kwargs)
                        duration = time.time() - start_time
                        logger.info(f"Tool '{tool_name}' completed successfully in {duration:.2f}s")
                        return result
                    except Exception as e:
                        last_exception = e
                        logger.warning(f"Tool '{tool_name}' attempt {attempt + 1} failed: {str(e)}")
                        if attempt < retries:
                            time.sleep(delay)
                
                logger.error(f"Tool '{tool_name}' failed after {retries + 1} attempts")
                raise last_exception
                
            self._tools[tool_name] = wrapper
            return wrapper
        return decorator

    def execute(self, name: str, *args, **kwargs) -> Any:
        """Execute a registered tool by name with caching for performance."""
        if name not in self._tools:
            raise ValueError(f"Tool '{name}' is not registered.")
            
        # Create a cache key using string representation of arguments
        cache_key = f"{name}_{str(args)}_{str(kwargs)}"
        
        if cache_key in self._cache:
            logger.info(f"CACHE HIT for tool '{name}'")
            return self._cache[cache_key]
            
        result = self._tools[name](*args, **kwargs)
        self._cache[cache_key] = result
        return result

    def list_tools(self) -> List[str]:
        return list(self._tools.keys())

# Global registry instance
registry = ToolRegistry()
