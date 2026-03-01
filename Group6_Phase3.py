import heapq  # heap operations


class ListNode:

    def __init__(self, product_id: str):
        self.product_id = product_id  # store product id
        self.next = None  # next node reference


class LinkedList:  # Singly linked list for category grouping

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


# -----------------------------
# AVL Tree (Self-Balancing)
# -----------------------------

class AVLNode:  # AVL node keyed by quantity

    def __init__(self, key: int, product_id: str):
        self.key = key  # quantity key
        self.product_id = product_id  # product id stored at node
        self.left = None  # left subtree
        self.right = None  # right subtree
        self.height = 1  # node height


class ProductAVL:  # Self-balancing AVL tree for quantities

    def __init__(self):
        self.root = None  # AVL root

    def _height(self, node) -> int:
        return node.height if node is not None else 0  # safe height

    def _balance(self, node) -> int:
        return self._height(node.left) - self._height(node.right)  # balance factor

    def _rotate_right(self, y):
        x = y.left  # new root
        t2 = x.right  # subtree to reconnect

        x.right = y  # rotate
        y.left = t2  # reconnect subtree

        y.height = 1 + max(self._height(y.left), self._height(y.right))  # update height
        x.height = 1 + max(self._height(x.left), self._height(x.right))  # update height
        return x

    def _rotate_left(self, x):
        y = x.right  # new root
        t2 = y.left  # subtree to reconnect

        y.left = x  # rotate
        x.right = t2  # reconnect subtree

        x.height = 1 + max(self._height(x.left), self._height(x.right))  # update height
        y.height = 1 + max(self._height(y.left), self._height(y.right))  # update height
        return y

    def insert(self, root, key: int, product_id: str):
        if root is None:  # empty spot found
            return AVLNode(key, product_id)  # insert new node here

        # Use (key, product_id) to keep ordering stable
        if (key, product_id) < (root.key, root.product_id):  # smaller goes left
            root.left = self.insert(root.left, key, product_id)
        else:  # larger/equal goes right
            root.right = self.insert(root.right, key, product_id)

        root.height = 1 + max(self._height(root.left), self._height(root.right))  # update height
        bal = self._balance(root)  # check balance

        # Left Left case
        if bal > 1 and (key, product_id) < (root.left.key, root.left.product_id):
            return self._rotate_right(root)

        # Right Right case
        if bal < -1 and (key, product_id) >= (root.right.key, root.right.product_id):
            return self._rotate_left(root)

        # Left Right case
        if bal > 1 and (key, product_id) >= (root.left.key, root.left.product_id):
            root.left = self._rotate_left(root.left)
            return self._rotate_right(root)

        # Right Left case
        if bal < -1 and (key, product_id) < (root.right.key, root.right.product_id):
            root.right = self._rotate_right(root.right)
            return self._rotate_left(root)

        return root  # return updated root

    def inorder(self, root, result: list) -> None:
        if root is None:  # base case
            return
        self.inorder(root.left, result)  # visit left
        result.append((root.key, root.product_id))  # visit node
        self.inorder(root.right, result)  # visit right


# -----------------------------
# Inventory System (Phase 3 Optimized)
# -----------------------------

REMOVED = "<removed>"  # lazy delete marker


class InventorySystem:

    def __init__(self):
        self.inventory = {}  # product_id -> record
        self.reorder_heap = []  # (deficit, seq, product_id) min-heap
        self.entry_finder = {}  # product_id -> heap entry
        self.seq = 0  # tie breaker for heap
        self.avl = ProductAVL()  # AVL index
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

        self.avl.root = self.avl.insert(self.avl.root, quantity, product_id)  # index by qty

        self._upsert_reorder_entry(product_id)  # update heap entry

    def update_quantity(self, product_id: str, change: int) -> None:
        if product_id not in self.inventory:  # must exist to update
            raise KeyError("Product not found.")

        old_qty = self.inventory[product_id]["quantity"]  # read current qty
        new_quantity = old_qty + change  # apply delta
        if new_quantity < 0:  # avoid invalid stock
            raise ValueError("Stock cannot be negative.")

        self.inventory[product_id]["quantity"] = new_quantity  # persist update

        self.avl.root = self.avl.insert(self.avl.root, new_quantity, product_id)  # reindex

        self._upsert_reorder_entry(product_id)  # update heap entry

    def remove_product(self, product_id: str) -> None:
        if product_id not in self.inventory:  # must exist to delete
            raise KeyError("Product not found.")

        category = self.inventory[product_id]["category"]  # read category for cleanup
        del self.inventory[product_id]  # remove from hash table

        if category in self.category_map:  # remove from category linked list
            self.category_map[category].remove(product_id)

        # remove from heap tracking (lazy)
        if product_id in self.entry_finder:
            self.entry_finder[product_id][2] = REMOVED  # mark stale
            del self.entry_finder[product_id]  # remove mapping

    def get_product(self, product_id: str):
        return self.inventory.get(product_id)  # safe lookup

    def get_items_by_category(self, category: str) -> list:  # Return item names for a category
        if category not in self.category_map:  # unknown category
            return []

        product_ids = self.category_map[category].to_list()  # ids from linked list

        names = []
        for pid in product_ids:  # translate ids to names
            if pid in self.inventory:  # ignore removed ids
                names.append(self.inventory[pid]["name"])
        return names

    def get_sorted_inventory_view(self, limit: int = None) -> list:  # Return (quantity, name) sorted by quantity
        pairs = []
        self.avl.inorder(self.avl.root, pairs)  # get (qty, product_id)

        out = []
        seen = set()  # avoid duplicates in output
        for qty, pid in pairs:  # map ids to names
            if pid in self.inventory and pid not in seen:  # ignore removed and duplicates
                out.append((qty, self.inventory[pid]["name"]))
                seen.add(pid)

        if limit is None:  # full result
            return out
        return out[:limit]  # partial result

    def _upsert_reorder_entry(self, product_id: str) -> None:
        data = self.inventory[product_id]  # read record
        deficit = data["quantity"] - data["reorder_level"]  # <= 0 means reorder

        # if not low-stock, remove from heap tracker if present
        if deficit > 0:
            if product_id in self.entry_finder:  # entry exists
                self.entry_finder[product_id][2] = REMOVED  # mark stale
                del self.entry_finder[product_id]  # remove mapping
            return

        # if already present, invalidate old entry
        if product_id in self.entry_finder:
            self.entry_finder[product_id][2] = REMOVED  # mark stale

        self.seq += 1  # bump tie breaker
        entry = [deficit, self.seq, product_id]  # list for mutability
        self.entry_finder[product_id] = entry  # track latest entry
        heapq.heappush(self.reorder_heap, entry)  # push into heap

    def get_next_reorder(self):  # Return next reorder item
        while self.reorder_heap:  # skip stale entries
            deficit, _, pid = heapq.heappop(self.reorder_heap)  # pop most urgent
            if pid != REMOVED and pid in self.inventory:  # valid entry
                name = self.inventory[pid]["name"]  # map to name
                if pid in self.entry_finder:  # consume latest
                    del self.entry_finder[pid]
                return (deficit, name)
        return None  # nothing valid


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

    # update missing product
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