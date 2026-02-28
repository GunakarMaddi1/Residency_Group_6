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

- `inventory_poc.py` – Main PoC implementation + demo test cases.

## How to Run

### 1) Run Demo Test Cases
```bash
python inventory_poc.py