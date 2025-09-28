#!/usr/bin/env python3
"""
Rock Music Network Data Loader

This script loads the rock music network dataset from local files.
It can be easily modified to load from GitHub URLs later.
"""

import networkx as nx
import pandas as pd
import os
from pathlib import Path

def load_rock_network():
    """
    Load the rock music network dataset.
    
    Returns:
        networkx.DiGraph: The rock music network
    """
    # Try to load from local files first
    dataset_dir = Path("rock_music_network_dataset")
    
    if dataset_dir.exists():
        # Load from local dataset directory
        graphml_path = dataset_dir / "rock_network_largest.graphml"
        if graphml_path.exists():
            print("Loading network from local GraphML file...")
            return nx.read_graphml(graphml_path)
        
        # Fallback to edge list
        edges_path = dataset_dir / "edges_filtered.tsv"
        if edges_path.exists():
            print("Loading network from local edge list...")
            G = nx.DiGraph()
            edges_df = pd.read_csv(edges_path, sep='\t', header=None, names=['source', 'target'])
            G.add_edges_from(edges_df.values)
            return G
    
    # If local files don't exist, try to load from current directory
    if os.path.exists("rock_network_largest.graphml"):
        print("Loading network from current directory...")
        return nx.read_graphml("rock_network_largest.graphml")
    
    if os.path.exists("edges_filtered.tsv"):
        print("Loading network from edge list in current directory...")
        G = nx.DiGraph()
        edges_df = pd.read_csv("edges_filtered.tsv", sep='\t', header=None, names=['source', 'target'])
        G.add_edges_from(edges_df.values)
        return G
    
    raise FileNotFoundError("Could not find the rock music network dataset files.")

def load_performers_list():
    """
    Load the list of rock performers.
    
    Returns:
        list: List of performer names
    """
    dataset_dir = Path("rock_music_network_dataset")
    
    if dataset_dir.exists():
        performers_path = dataset_dir / "Rock Bands.txt"
        if performers_path.exists():
            with open(performers_path, 'r', encoding='utf-8') as f:
                return [line.strip() for line in f if line.strip()]
    
    # Fallback to current directory
    if os.path.exists("Rock Bands.txt"):
        with open("Rock Bands.txt", 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip()]
    
    raise FileNotFoundError("Could not find the Rock Bands.txt file.")

def get_network_info(G):
    """
    Get basic information about the network.
    
    Args:
        G (networkx.DiGraph): The network graph
        
    Returns:
        dict: Network information
    """
    return {
        'nodes': G.number_of_nodes(),
        'edges': G.number_of_edges(),
        'density': nx.density(G),
        'average_in_degree': sum(d for n, d in G.in_degree()) / G.number_of_nodes(),
        'average_out_degree': sum(d for n, d in G.out_degree()) / G.number_of_nodes(),
    }

# Example usage
if __name__ == "__main__":
    try:
        G = load_rock_network()
        info = get_network_info(G)
        print(f"✓ Loaded rock music network: {info['nodes']} nodes, {info['edges']} edges")
        
        performers = load_performers_list()
        print(f"✓ Loaded {len(performers)} performers")
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Make sure the dataset files are available.")
