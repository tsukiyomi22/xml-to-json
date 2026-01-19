# XML to JSON Converter
=====================================

A Python project that converts XML files to JSON format.

## Features
---------

*   Converts XML files to JSON with minimal modifications
*   Supports nested XML structures and attributes
*   Customizable output formatting options

## Installation
--------------

```bash
pip install -r requirements.txt
```

## Usage Examples
-----------------

### Convert an XML file to JSON

```python
from xml_to_json import XmlToJsonConverter

converter = XmlToJsonConverter('input.xml')
json_data = converter.convert()

# Print the resulting JSON data
print(json_data)
```

### Convert a directory of XML files to JSON

```python
import os

xml_to_json_converter = XmlToJsonConverter()
for file in os.listdir('.'):
    if file.endswith('.xml'):
        converter = xml_to_json_converter(file)
        json_data = converter.convert()
        with open(f"{file.split('.')[0]}.json", 'w') as f:
            f.write(json_data)
```

## Project Requirements
----------------------

*   Python 3.8+
*   `xmltodict` library for XML parsing

Note: Make sure to install the required libraries by running `pip install -r requirements.txt` before using this project.