class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
    
    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert(self.root, key)
            
    def _insert(self, current, key):
        if key < current.key:
            if current.left is None:
                current.left = Node(key)
            else:
                self._insert(current.left, key)
        elif key > current.key:
            if current.right is None:
                current.right = Node(key)
            else:
                self._insert(current.right, key)

    def search(self, key):
        return self._search(self.root, key)
        
    def _search(self, current, key):
        if current is None:
            return False
        if current.key == key:
            return True
        elif key < current.key:
            return self._search(current.left, key)
        else:
            return self._search(current.right, key)

    def inorder_traversal(self):
        result = []
        self._inorder(self.root, result)
        print("Inorder Traversal:", " -> ".join(map(str, result)))
        
    def _inorder(self, current, result):
        if current is not None:
            self._inorder(current.left, result)
            result.append(current.key)
            self._inorder(current.right, result)

    def delete(self, key):
        self.root = self._delete(self.root, key)
        
    def _delete(self, current, key):
        if current is None:
            return current
        
        if key < current.key:
            current.left = self._delete(current.left, key)
        elif key > current.key:
            current.right = self._delete(current.right, key)
        else:
            if current.left is None:
                return current.right
            elif current.right is None:
                return current.left
                
            temp = self._min_value_node(current.right)
            current.key = temp.key
            current.right = self._delete(current.right, temp.key)
            
        return current

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current


# Task 2: Graph Representation + BFS and DFS

class Graph:
    def __init__(self):
        self.adj_list = {}
        
    def add_edge(self, u, v, weight):
        if u not in self.adj_list:
            self.adj_list[u] = []
        if v not in self.adj_list:
            self.adj_list[v] = []
        self.adj_list[u].append((v, weight))
        
    def print_graph(self):
        print("Graph Adjacency List:")
        for node in sorted(self.adj_list.keys()):
            edges = [f"{v}({w})" for v, w in self.adj_list[node]]
            print(f"{node} -> {', '.join(edges)}")
            
    def bfs(self, start):
        visited = set()
        queue = [start]
        visited.add(start)
        traversal = []
        
        while queue:
            current = queue.pop(0)
            traversal.append(current)
            
            for neighbor, weight in self.adj_list.get(current, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    
        print(f"BFS Traversal starting from {start}:", " -> ".join(traversal))
        
    def dfs(self, start):
        visited = set()
        traversal = []
        self._dfs_util(start, visited, traversal)
        print(f"DFS Traversal starting from {start}:", " -> ".join(traversal))
        
    def _dfs_util(self, current, visited, traversal):
        visited.add(current)
        traversal.append(current)
        for neighbor, weight in self.adj_list.get(current, []):
            if neighbor not in visited:
                self._dfs_util(neighbor, visited, traversal)


# Task 3: Hash Table with Separate Chaining

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]
        
    def _hash(self, key):
        return key % self.size
        
    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.table[index]
        
        for i, kv in enumerate(bucket):
            k, v = kv
            if k == key:
                bucket[i] = (key, value)
                return
                
        bucket.append((key, value))
        
    def get(self, key):
        index = self._hash(key)
        bucket = self.table[index]
        
        for k, v in bucket:
            if k == key:
                return v
        return None
        
    def delete(self, key):
        index = self._hash(key)
        bucket = self.table[index]
        
        for i, kv in enumerate(bucket):
            k, v = kv
            if k == key:
                del bucket[i]
                return True
        return False
        
    def display(self):
        print("Hash Table State:")
        for i in range(self.size):
            chain = " -> ".join([f"[{k}:{v}]" for k, v in self.table[i]])
            print(f"Bucket {i}: {chain if chain else 'Empty'}")


def main():
    print("TASK 1: BINARY SEARCH TREE")
    
    bst = BST()
    keys_to_insert = [50, 30, 70, 20, 40, 60, 80]
    print(f"Inserting keys: {keys_to_insert}")
    for key in keys_to_insert:
        bst.insert(key)
        
    bst.inorder_traversal()
    
    print(f"\nSearching for 20: {'Found' if bst.search(20) else 'Not Found'}")
    print(f"Searching for 90: {'Found' if bst.search(90) else 'Not Found'}")
    
    print("\nDemonstrating Deletions (All 3 Cases):")
    print("Deleting 20 (Case 1: Leaf node)")
    bst.delete(20)
    bst.inorder_traversal()
    
    print("\nDeleting 30 (Case 2: Node with one child)")
    bst.delete(30)
    bst.inorder_traversal()
    
    print("\nDeleting 50 (Case 3: Node with two children)")
    bst.delete(50)
    bst.inorder_traversal()
    
    print("\nTASK 2: GRAPH REPRESENTATION (BFS & DFS)")
    
    g = Graph()
    edges = [
        ('A', 'B', 2), ('A', 'C', 4), 
        ('B', 'D', 7), ('B', 'E', 3), 
        ('C', 'E', 1), ('D', 'F', 5), 
        ('E', 'D', 2), ('E', 'F', 6), 
        ('C', 'F', 8)
    ]
    for u, v, w in edges:
        g.add_edge(u, v, w)
        
    g.print_graph()
    print()
    g.bfs('A')
    g.dfs('A')


    print("\nTASK 3: HASH TABLE WITH SEPARATE CHAINING")
    
    ht = HashTable(size=5)
    
    hash_keys = [10, 15, 20, 7, 12]
    print(f"Inserting keys: {hash_keys} into Hash Table of size 5 (using key % 5)")
    for key in hash_keys:
        ht.insert(key, f"Value_{key}")
        
    print("\nHash Table after insertions:")
    ht.display()
    
    print(f"\nRetrieving key 10: {ht.get(10)}")
    print(f"Retrieving key 7: {ht.get(7)}")
    print(f"Retrieving key 15: {ht.get(15)}")
    
    print("\nDemonstrating Collision Resolution by deleting from a chain:")
    print("Deleting key 15 (which collides with 10 and 20 in Bucket 0)")
    ht.delete(15)
    ht.display()
    
if __name__ == "__main__":
    main()