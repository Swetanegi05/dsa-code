# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # Add a new node at the end
    def add(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # Subtract a value from each node
    def subtract(self, value):
        current = self.head
        while current:
            current.data -= value
            current = current.next
            
    #remove_nod
     def remove_node(self,value):
        """Remove first occurence of a node
        with the given value"""
          current = self.head
        
        #If list is empty
    if not current:
        print("List is empty.")
        return

    #If head node itself holds the value
    if current.data == value:
        self.head = current.next

    #If not found
    if not current:
        print(f"Value{value}not foundin list.")
        return

    #unlink the code
    prev.next = current.next
    
    #sum_node
    def sum_nodes(self):
        """Return the sum of all node vlaues"""
         total = 0
         current = self.head
         while current:
             total +=current.data
             current = current.next
             return total
             
    # Print the linked list
    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# Example usage
ll = LinkedList()
ll.add(10)
ll.add(20)
ll.add(30)

print("Original Linked List:")
ll.print_list()

ll.subtract(5)
print("After subtracting 5 from each node:")
ll.print_list()

print("/nRemoving node with value 10.")
11.remove_node(10)
11.print_list()

print("\nSum of nodes:",11.sum_nodes())

