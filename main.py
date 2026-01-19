import xmltodict
import json
import os

def convert_xml_to_json(xml_file_path: str) -> None:
    """
    Converts an XML file to a JSON file.

    Args:
        xml_file_path (str): The path to the XML file to be converted.
    """

    try:
        # Open and read the XML file
        with open(xml_file_path, 'r') as xml_file:
            xml_data = xml_file.read()

        # Parse the XML data into a Python dictionary
        xml_dict = xmltodict.parse(xml_data)

        # Convert the dictionary to JSON format
        json_data = json.dumps(xml_dict, indent=4)

        # Get the file extension and name from the input path
        file_name, file_extension = os.path.splitext(xml_file_path)
        json_file_path = f"{file_name}.json"

        # Write the JSON data to a new file
        with open(json_file_path, 'w') as json_file:
            json_file.write(json_data)

    except FileNotFoundError:
        print(f"Error: The XML file '{xml_file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    # Example usage
    convert_xml_to_json("example.xml")