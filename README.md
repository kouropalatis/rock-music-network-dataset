# Rock Music Network Dataset

## Quick Start

1. Make sure you have the required Python packages:
   ```bash
   pip install networkx pandas matplotlib
   ```

2. Load the dataset in your Python script or Jupyter notebook:
   ```python
   from load_rock_network import load_rock_network, load_performers_list
   
   # Load the network
   G = load_rock_network()
   performers = load_performers_list()
   
   print(f"Loaded {G.number_of_nodes()} performers with {G.number_of_edges()} connections")
   ```

## Files

- `rock_network_largest.graphml` - Complete network (482 nodes, 7,952 edges)
- `edges_filtered.tsv` - Edge list format
- `Rock Bands.txt` - List of all performers
- `load_rock_network.py` - Data loading utility

## Dataset Statistics

- **Nodes**: 482 rock performers/bands
- **Edges**: 7,952 directed connections
- **Source**: Wikipedia internal links
- **Format**: Directed graph with node attributes

## Usage in Jupyter Notebook

```python
# Import the loader
from load_rock_network import load_rock_network, load_performers_list, get_network_info

# Load data
G = load_rock_network()
performers = load_performers_list()

# Get basic stats
info = get_network_info(G)
print(f"Network: {info['nodes']} nodes, {info['edges']} edges")
```
