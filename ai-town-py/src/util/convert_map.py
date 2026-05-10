import json 


def convert_map(input_file, output_file):
    with open(input_file, 'r') as f:
        data = json.load(f)

    # Assuming the input JSON has a structure like {"map": [[...], [...], ...]}
    map_data = data.get('map', [])

    # Convert the map data to the desired format (e.g., a list of lists)
    converted_map = []
    for row in map_data:
        converted_row = []
        for cell in row:
            # Convert each cell to the desired format (e.g., int, string, etc.)
            converted_row.append(cell)  # Modify this line as needed
        converted_map.append(converted_row)

    # Save the converted map to the output file
    with open(output_file, 'w') as f:
        json.dump({'converted_map': converted_map}, f, indent=4)