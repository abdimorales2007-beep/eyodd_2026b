from S02t0201_linked_list import Node 

class stack:
    def __init__(self):
        self.top = None
        self.size = 0  # Corregido: iniciar en 0

    def is_empty(self): 
        return self.size == 0  # Corregido: comparar con 0

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        if self.is_empty():
            return None
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    def peek(self):
        if self.is_empty():
            return None 
        return self.top.data

    def clear(self):
        self.top = None
        self.size = 0

    def get_size(self):  # Corregido: renombrado para no chocar con self.size
        return self.size

    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values)

# FUNCION PRINCIPAL
def main():
    book_stack = stack()  # Corregido: agregados paréntesis

    # Corregido: usar el método .push()
    book_stack.push("Investor coach")
    book_stack.push("Vivir de las Fibras")
    book_stack.push("pequeño cerdo capitalista")
    book_stack.push("Money Coach")
    book_stack.push("padre rico padre pobre")

    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden:")
    
    # Corregido: condición while y paréntesis en .pop()
    while not book_stack.is_empty():
        print(book_stack.pop())

if __name__ == "__main__":  # Corregido: espacio después de 'if' e indentación
    main()