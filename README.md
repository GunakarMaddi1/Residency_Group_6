# Residency_Group_6
# Phase 2 – Proof of Concept (PoC): Dynamic Inventory Management System

This repository contains the Phase 2 Proof of Concept implementation for the **Dynamic Inventory Management System**.  
The goal of this phase is to demonstrate the **core operations** of the data structures designed in Phase 1 using Python.

## What’s Implemented (Phase 2)

The PoC integrates the following data structures:

- **Hash Table (Python `dict`)**: Stores product records and supports fast lookup/update.
- **Binary Search Tree (BST)**: Supports ordered reporting (sorted by quantity).
- **Min-Heap (`heapq`)**: Prioritizes low-stock items for reorder decisions.
- **Linked List**: Groups products dynamically by category.

## Key Operations Demonstrated

- Add product (insertion)
- Update stock quantity
- Remove product (deletion)
- View products by category (linked list traversal)
- Generate sorted inventory view (BST inorder traversal)
- Reorder prioritization (heap pop of most urgent item)
- Edge cases (duplicate insert, missing item update, negative stock prevention)

## Files

- `Group6_Phase2.py` – Main PoC implementation + demo test cases.

## How to Run

### 1. Run Demo Test Cases
```bash
python Group6_Phase2.py

# Phase 3 – Optimization, Scaling, and Final Evaluation  
Dynamic Inventory Management System

## Overview

Phase 3 focuses on optimizing the Phase 2 proof-of-concept implementation and evaluating its scalability. The primary goal of this phase is to improve structural efficiency, reduce performance bottlenecks, and compare results against the Phase 2 implementation.

## Key Improvements Over Phase 2

- Replaced the unbalanced Binary Search Tree (BST) with an AVL Tree for stable logarithmic performance.
- Implemented a lazy heap update strategy to reduce duplicate reorder entries.
- Improved sorted reporting stability for large datasets.
- Added benchmarking to compare Phase 2 and Phase 3 performance.

## Files

- `Group6_Phase3.py`  
  Optimized implementation using AVL Tree and lazy heap updates. Includes demo test cases.

- `benchmark_phase3.py`  
  Benchmark script used to compare runtime performance between Phase 2 and Phase 3.

## How to Run

### Run Phase 3 Demo Tests
```bash
python Group6_Phase3.py