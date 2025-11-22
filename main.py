def display_board(board):
    """
    Muestra el tablero actualizado en pantalla.
    
    Args:
        board (list of list): Lista de listas que representa el tablero de juego.
    """
    print("+-------+-------+-------+")
    for row in board:
        for column in row:
            print(f"|   {column}  ", end=" ")
        print("|\n+-------+-------+-------+")


def search(board, value):
    """
    Busca un valor dentro de una matriz y devuelve su posición (row, column) si es que
    se encuentra.
    
    Args:
        board (list of list): Lista de listas que representa el tablero de juego.
        value (int): Valor a buscar en la matriz.
    """
    for i, row in enumerate(board):
        for j, column in enumerate(row):
            if column == value:
                return (i, j)
    return None
    

def enter_move(board):
    """
    Permite al jugador ingresar su movimiento en el tablero.
    
    Args:
        board (list of list): Lista de listas que representa el tablero de juego.
    """
    while True:
        while True:
            try:
                move = int(input("Ingresa tu movimiento (1-9): "))
            except ValueError:
                print("Entrada inválida.")
                continue
            break
        
        if 0 < move < 10:
            break
        else:
            print("Número fuera de rango.")
            
    # Modificar matriz
    row, column = search(board, move)
    board[row][column] = "O"
    


def make_list_of_free_fields(board):
    # La función examina el tablero y construye una lista de todos los cuadros vacíos. 
    # La lista esta compuesta por tuplas, cada tupla es un par de números que indican la fila y columna.
    pass


def victory_for(board, sign):
    # La función analiza el estatus del tablero para verificar si 
    # el jugador que utiliza las 'O's o las 'X's ha ganado el juego.
    pass
    

def draw_move(board):
    # La función dibuja el movimiento de la máquina y actualiza el tablero.
    pass


def main():
    """Función principal que ejecuta la lógica del programa."""
    board = [
        [1,2,3],
        [4,"X",6], # La máquina siempre hace el primer moviento en el centro
        [7,8,9]
    ]
    display_board(board)
    enter_move(board)


if __name__ == "__main__":
    main()