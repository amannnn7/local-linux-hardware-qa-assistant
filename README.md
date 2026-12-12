# Local Linux Hardware Q&A Assistant

A command-line assistant that answers natural-language questions about
Linux hardware using a local LLM, controlled tool calling, and
deterministic hardware collectors.

## Features

-   **CPU information:** processor model, architecture, cores, and
    logical CPUs (threads).
-   **Memory information:** total, available, used, and swap memory.
-   **Storage information:** detected block devices, sizes, filesystems,
    and read/write status.
-   Natural-language questions through a locally running LLM.
-   Allow-listed hardware inspection tools.
-   Python validation before tool execution.
-   Deterministic formatting of hardware measurements.
-   Follow-up questions using conversation context.
-   Safe handling of unsupported questions.
-   Local inference through Ollama; no external cloud LLM API is
    required.

## Architecture

``` text
User
 |
 v
CLI (app/main.py)
 |
 v
Assistant (app/assistant.py)
 |
 +--> Topic identification and follow-up context
 |
 v
Local LLM - Ollama (app/llm.py)
 |
 v
Allow-listed Tool Registry (app/tool_registry.py)
 |
 +-------------------+
 |         |         |
 v         v         v
 CPU      Memory   Storage
Collector Collector Collector
 |         |         |
 +---------+---------+
           |
           v
    Structured results
           |
           v
 Deterministic Python formatter
           |
           v
       CLI response
```

The assistant identifies the supported topic and uses the local LLM to
select an approved tool. The tool registry validates the selection
before execution. Python collectors retrieve the hardware data, and a
deterministic Python formatter produces the final measurements rather
than relying on the LLM to calculate or invent them.

## Technology Stack

-   Python 3
-   Ollama
-   Qwen3 1.7B
-   psutil
-   Pydantic
-   Linux system utilities: `lscpu` and `lsblk`
-   pytest
-   Ubuntu on WSL2 for development and testing on Windows

## Requirements

-   Python 3.10 or newer
-   Ollama installed and running
-   Qwen3 1.7B model downloaded
-   Linux environment with `lscpu` and `lsblk`
-   Internet access for the initial Ollama installation and model
    download

After the model has been downloaded, the application uses local
inference.

## Setup on Ubuntu / WSL2

### 1. Install system dependencies

``` bash
sudo apt update
sudo apt install python3 python3-venv python3-pip util-linux
```

### 2. Create and activate a virtual environment

From the project root:

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python packages

``` bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 4. Install Ollama and download the model

Install Ollama using its official instructions:

https://ollama.com/download

Download the model:

``` bash
ollama pull qwen3:1.7b
```

Ensure the Ollama service is running before starting the application.

### 5. Run the application

From the project root, with the virtual environment activated:

``` bash
PYTHONPATH=. python -m app.main
```

## Running from Windows PowerShell with WSL2

If the project is extracted under your Windows Downloads folder at:

`Downloads\Local-Linux-Hardware-QA-Assistant\hardware-assistant`

and the virtual environment has been created there from WSL, run this
from PowerShell:

``` powershell
wsl -d Ubuntu -- bash -c "cd /mnt/c/Users/$env:USERNAME/Downloads/Local-Linux-Hardware-QA-Assistant/hardware-assistant && PYTHONPATH=. ./venv/bin/python -m app.main"
```

This runs the Linux application inside Ubuntu on WSL2. It does not run
the Linux-specific collectors natively in Windows.

## Example Questions

``` text
Which processor model is installed?
How many CPU cores do I have?
What about threads?
How much RAM do I have?
How much of it is currently used?
How much of it is available?
What storage devices are detected?
```

Unsupported questions, such as battery health or GPU information, are
rejected rather than answered with guesses.

## Safety and Reliability

-   Only registered hardware tools can be executed.
-   The LLM does not generate or execute arbitrary shell commands.
-   Tool selections and arguments are validated before execution.
-   Hardware collectors use fixed system commands.
-   Hardware measurements are collected by Python rather than invented
    by the LLM.
-   Unsupported hardware questions are rejected.
-   Collection errors are handled without enabling arbitrary command
    execution.
-   The application is designed for read-only hardware inspection and
    does not intentionally modify hardware configuration or system
    files.

## Hardware Support and Limitations

Currently supported:

-   CPU
-   RAM and swap
-   Storage devices

Not currently supported:

-   GPU specifications
-   Battery health
-   CPU temperature
-   Fan speed
-   Wi-Fi and Bluetooth hardware
-   Motherboard and BIOS details

### WSL2 limitation

This project was developed and tested inside Ubuntu on WSL2.

WSL2 exposes virtualized hardware information. CPU, memory, and storage
values returned in this environment may not represent the physical
laptop's actual hardware. For example, storage devices shown by WSL2 may
be virtual devices.

Native Linux hardware testing has not yet been performed, so native
Linux hardware coverage is not claimed.

## Privacy

The application uses a locally running Ollama model. Hardware
information is collected locally and sent to the local Ollama API for
tool selection. The application does not require an external cloud LLM
API.

## Testing

Run the automated test suite from the project root:

``` bash
PYTHONPATH=. python -m pytest -q
```

The current automated unit tests mock live LLM interaction, allowing
them to run without model inference.

Manual integration testing was also performed using the local Ollama
model. The separate integration demo can be run with:

``` bash
PYTHONPATH=. python scripts/llm_integration_demo.py
```

The integration demo requires Ollama to be running and the `qwen3:1.7b`
model to be available.

## Project Structure

``` text
hardware-assistant/
|
|-- app/
|   |-- collectors/
|   |   |-- cpu.py
|   |   |-- memory.py
|   |   |-- storage.py
|   |
|   |-- parsers/
|   |-- schemas/
|   |   |-- hardware.py
|   |
|   |-- assistant.py
|   |-- llm.py
|   |-- main.py
|   |-- tool_registry.py
|
|-- scripts/
|   |-- llm_integration_demo.py
|   |-- test_tool_call.py
|
|-- tests/
|   |-- fixtures/
|   |-- test_assistant.py
|   |-- test_tool_registry.py
|
|-- requirements.txt
|-- requirements-dev.txt
|-- README.md
|-- .gitignore
```

Some directories may be empty or reserved for future development.

## Future Improvements

-   Native Linux hardware validation.
-   GPU and battery information collectors.
-   More robust hardware parsing across Linux distributions.
-   Improved response latency.
-   Additional automated integration tests.
-   Broader hardware-specific follow-up question coverage.

## License

This project was created as a technical demonstration of safe LLM tool
calling and Linux hardware inspection.
