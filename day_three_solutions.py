def transform_map_into_array(string_map):
    rows = string_map.split()
    array_map = [list(x) for x in rows]
    return array_map

def identify_square(array_map):
    if array_map[0][0] != "#":
        return False
    if array_map[0][-1] != "#":
        return False
    if array_map[-1][0] != "#":
        return False
    if array_map[-1][-1] != "#":
        return False
    else:
        return True

def cut_map_by_step(initial_map, step=1):
    rows_cut_map = initial_map[:-step]
    cut_map = []
    for row in rows_cut_map:
        columns_cut = row[:-step]
        cut_map.append(columns_cut)
    return cut_map

def grab_matrix_from_point(initial_matrix, point):
    rows_cut_to_point = initial_matrix[point[0]:]
    cut_map = []
    for row in rows_cut_to_point:
        columns_cut = row[point[1]:]
        cut_map.append(columns_cut)

    return cut_map

def cut_matrix_to_square(initial_matrix):
    number_of_rows = len(initial_matrix)
    number_of_columns = len(initial_matrix[0])
    if number_of_columns > number_of_rows:
        cut_axis = "columns"
    elif number_of_rows > number_of_columns:
        cut_axis = "rows"
    else:
        # The matrix is already a square so we don't cut
        return initial_matrix

    cut_size = abs(number_of_rows - number_of_columns)

    if cut_axis == "columns":
        result_matrix = []
        for row in initial_matrix:
            result_matrix.append(row[:-cut_size])

    elif cut_axis == "rows":
        result_matrix = initial_matrix[:-cut_size]

    return result_matrix


def extract_squares(initial_matrix):
    square_count = 0
    working_matrix = initial_matrix
    for i in range(len(initial_matrix) - 1):
        is_square = identify_square(working_matrix)
        if is_square:
            square_count += 1

        working_matrix = cut_map_by_step(working_matrix)
    return square_count

def search_forest(initial_matrix):
    print
    square_count = 0
    for i in range(len(initial_matrix) - 1):
        for j in range(len(initial_matrix[i]) - 1):
            if initial_matrix[i][j] == "#":
                search_matrix = grab_matrix_from_point(initial_matrix, (i,j))
                square_search_matrix = cut_matrix_to_square(search_matrix)
                squares_in_search_matrix = extract_squares(square_search_matrix)
                square_count += squares_in_search_matrix

    return square_count


test = "#..#\n.##.\n.##.\n#..#"

second_test= "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#"
third_test = "#.#.#\n.....\n#.#.#\n.....\n#.#.#"

test_array = transform_map_into_array(test)
second_test_array = transform_map_into_array(second_test)
third_test_array = transform_map_into_array(third_test)


print(search_forest(test_array))
print(search_forest(second_test_array))
print(search_forest(third_test_array))


# final part of the first part

with open("./day_three_map", "r") as file:
    forest_map = transform_map_into_array(file.read())

print(search_forest(forest_map))