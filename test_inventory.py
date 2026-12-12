from pprint import pprint

from app.collectors.cpu import get_cpu_info
from app.collectors.memory import get_memory_info
from app.collectors.storage import get_storage_info
from app.schemas.hardware import HardwareInventory


inventory = HardwareInventory(
    cpu=get_cpu_info(),
    memory=get_memory_info(),
    storage=get_storage_info()
)

pprint(inventory.model_dump())
