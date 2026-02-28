import heapq  # heap operations

class ListNode:

    def __init__(self, product_id: str):
        self.product_id = product_id  # store product id
        self.next = None  # next node reference


class LinkedList:     #Singly linked list for category grouping

    def __init__(self):
        self.head = None  # start of the list

    def add(self, product_id: str) -> None:
        node = ListNode(product_id)  # create new node
        node.next = self.head  # point new node to current head
        self.head = node  # update head to new node

    def remove(self, product_id: str) -> bool:
        prev = None  # track previous node
        curr = self.head  # start traversal at head

        while curr is not None:  # walk until end of list
            if curr.product_id == product_id:  # target match found
                if prev is None:  # deleting the head node case
                    self.head = curr.next  # move head forward
                else:  # deleting a middle or tail node case
                    prev.next = curr.next  # skip current node
                return True  # removal succeeded

            prev = curr  # move prev forward
            curr = curr.next  # move curr forward

        return False  # target id not found

    def to_list(self) -> list:
        out = []  # collect results
        curr = self.head  # begin at head

        while curr is not None:  # iterate through nodes
            out.append(curr.product_id)  # record current id
            curr = curr.next  # step to next node

        return out  # return collected ids


class TreeNode: #BST node keyed by quantity.

    def __init__(self, key: int, product_id: str):
        self.key = key  # quantity key
        self.product_id = product_id  # product id stored at node
        self.left = None  # left subtree
        self.right = None  # right subtree


class ProductBST: #Binary search tree for product quantities.

    def __init__(self):
        self.root = None  # BST root

    def insert(self, root: TreeNode, key: int, product_id: str) -> TreeNode:
        if root is None:  # empty spot found
            return TreeNode(key, product_id)  # insert new node here

        if key < root.key:  # smaller keys go left
            root.left = self.insert(root.left, key, product_id)  # recurse left
        else:  # larger/equal keys go right
            root.right = self.insert(root.right, key, product_id)  # recurse right

        return root  # return updated root

    def inorder(self, root: TreeNode, result: list) -> None:
        if root is None:  # base case
            return

        self.inorder(root.left, result)  # visit left subtree first
        result.append((root.key, root.product_id))  # then visit node
        self.inorder(root.right, result)  # then visit right subtree

class InventorySystem:

    def __init__(self):
        self.inventory = {}  # product_id -> record
        self.reorder_heap = []  # (deficit, product_id) min-heap
        self.bst = ProductBST()  # quantity-based BST index
        self.category_map = {}  # category -> LinkedList(product_ids)

    def add_product(self, product_id: str, name: str, quantity: int, price: float,
                    reorder_level: int, category: str) -> None:

        if product_id in self.inventory:  # prevent duplicate keys
            raise ValueError("Product already exists.")
        if quantity < 0 or price < 0 or reorder_level < 0:  # basic validation
            raise ValueError("Negative values are not allowed.")

        self.inventory[product_id] = {  # store record in hash table
            "name": name,
            "quantity": quantity,
            "price": price,
            "reorder_level": reorder_level,
            "category": category
        }

        if category not in self.category_map:  # create bucket if missing
            self.category_map[category] = LinkedList()
        self.category_map[category].add(product_id)  # group product under category

        self.bst.root = self.bst.insert(self.bst.root, quantity, product_id)  # index by qty

        self._push_reorder_if_needed(product_id)  # update heap if low stock

    def update_quantity(self, product_id: str, change: int) -> None:
        if product_id not in self.inventory:  # must exist to update
            raise KeyError("Product not found.")

        old_qty = self.inventory[product_id]["quantity"]  # read current qty
        new_quantity = old_qty + change  # apply delta
        if new_quantity < 0:  # avoid invalid stock
            raise ValueError("Stock cannot be negative.")

        self.inventory[product_id]["quantity"] = new_quantity  # persist update

        self.bst.root = self.bst.insert(self.bst.root, new_quantity, product_id)  # reindex

        self._push_reorder_if_needed(product_id)  # update heap if low stock

    def remove_product(self, product_id: str) -> None:
        if product_id not in self.inventory:  # must exist to delete
            raise KeyError("Product not found.")

        category = self.inventory[product_id]["category"]  # read category for cleanup
        del self.inventory[product_id]  # remove from hash table

        if category in self.category_map:  # remove from category linked list
            self.category_map[category].remove(product_id)

    def get_product(self, product_id: str):
        return self.inventory.get(product_id)  # safe lookup

    def get_items_by_category(self, category: str) -> list: #Return item names for a category
        if category not in self.category_map:  # unknown category
            return []

        product_ids = self.category_map[category].to_list()  # ids from linked list

        names = []
        for pid in product_ids:  # translate ids to names
            if pid in self.inventory:  # ignore removed ids
                names.append(self.inventory[pid]["name"])
        return names

    def get_sorted_inventory_view(self, limit: int = None) -> list: #Return (quantity, name) sorted by quantity (BST inorder).
        pairs = []
        self.bst.inorder(self.bst.root, pairs)  # get (qty, product_id)

        out = []
        for qty, pid in pairs:  # map ids to names
            if pid in self.inventory:  # ignore removed ids
                out.append((qty, self.inventory[pid]["name"]))

        if limit is None:  # full result
            return out
        return out[:limit]  # partial result

    def _push_reorder_if_needed(self, product_id: str) -> None:
        data = self.inventory[product_id]  # read record
        deficit = data["quantity"] - data["reorder_level"]  # <= 0 means reorder
        if deficit <= 0:  # only track low-stock items
            heapq.heappush(self.reorder_heap, (deficit, product_id))  # push priority entry

    def get_next_reorder(self): #Return next reorder item
        if not self.reorder_heap:  # nothing to reorder
            return None

        deficit, pid = heapq.heappop(self.reorder_heap)  # pop most urgent
        name = self.inventory[pid]["name"] if pid in self.inventory else pid  # map to name
        return (deficit, name)

def demo_tests() -> None:
    system = InventorySystem()
    
    # Insert products
  
    print("\nAdd products")
    system.add_product("P1", "Laptop", 10, 999.99, 5, "Electronics")
    system.add_product("P2", "Mouse", 3, 19.99, 5, "Accessories")
    system.add_product("P3", "Keyboard", 2, 49.99, 5, "Accessories")
    system.add_product("P4", "Basketball", 6, 100.99, 5, "Sports")

    # Category grouping 
    print("Category grouping:", system.get_items_by_category("Accessories"))

    # Update quantity
    print("\nUpdate quantity")
    system.update_quantity("P1", -6)  # 10 -> 4
    print("Current Quantity:", system.get_product("P1")["quantity"])

    # Reorder priority
    print("Reorder trigger:", system.get_next_reorder())

    # Sorted view
    print("Sorted inventory view:", system.get_sorted_inventory_view(limit=10))

    # Remove product
    print("\n Remove product")
    system.remove_product("P2")
    print("P2 Count:", system.get_product("P2"))
    print("Removed product should not be present:", system.get_items_by_category("Accessories"))

    # duplicate add
    print("\n duplicate product id")
    try:
        system.add_product("P1", "Laptop", 1, 1.0, 1, "Electronics")
        print("Actual: No error (unexpected)")
    except ValueError as e:
        print("Actual: Error raised (expected):", str(e))

    #update missing product
    print("\n update missing product")
    try:
        system.update_quantity("PX", -1)
        print("No error (unexpected)")
    except KeyError as e:
        print("Error raised (expected):", str(e))

    # negative stock protection
    print("prevent negative stock")
    try:
        system.update_quantity("P3", -999)
        print("No error (unexpected)")
    except ValueError as e:
        print("Error raised (expected):", str(e))

if __name__ == "__main__":
    demo_tests()