from pprint import pprint
from app.tool_registry import execute_tool

print("Testing CPU tool:")
pprint(execute_tool("get_cpu_info"))

print("\nTesting RAM tool:")
pprint(execute_tool("get_memory_info"))

print("\nTesting invalid tool:")
pprint(execute_tool("delete_files"))
