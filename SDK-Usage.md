# SDK Usage  

The Aurora CloudBank Symbolic Python SDK allows you to interact with the core system programmatically. It provides wrappers around the REST endpoints and convenience functions for memory, quantum, AI, telemetry, ethics, and synergy services.  

## Installation  

After cloning and installing the project (see Installation page), you can install the SDK extras:  

```
pip install -e .[sdk]
```  

## Basic Example  

Here's a basic example of using the SDK to insert and query memory:  

```python
from aurora_sdk import MemoryClient

# instantiate client; default configuration reads from environment variables
client = MemoryClient()

# insert a vector-symbolic memory item
item_id = client.insert({"text": "Hello world", "metadata": {"source": "example"}})

# query the memory for similar items
results = client.query("Hello", top_k=5)
for res in results:
    print(res.item, res.score)
```  

## Scenario Execution  

To run a quantum scenario via the SDK:  

```python
from aurora_sdk import ScenarioClient

scenario_client = ScenarioClient()

job = scenario_client.run(
    name="maxcut",
    n_qubits=4,
    backend="simulator",
    params={"instance": "maxcut_sample"}
)
print(job.status)
```  

## Documentation  

Refer to the API Catalog page for detailed documentation of each client class and method. The SDK also includes CLI tools; run `aurora --help` after installation to explore available commands.
