from app.collectors.cpu import get_cpu_info
from app.collectors.memory import get_memory_info
from app.collectors.storage import get_storage_info
from app.schemas.hardware import CollectorResult


collectors = {
    "CPU": get_cpu_info(),
    "Memory": get_memory_info(),
    "Storage": get_storage_info(),
}

for name, result in collectors.items():
    validated = CollectorResult(**result)

    print(f"\n{name}")
    print("Status:", validated.status)
    print("Environment:", validated.environment)
    print("Hardware scope:", validated.hardware_scope)
    print("Limitations:", validated.limitations)
