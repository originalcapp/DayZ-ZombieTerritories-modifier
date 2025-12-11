import xml.etree.ElementTree as ET
import math

xml_file = "zombie_territories.xml"        # input XML file
output_file = "zombie_territories_new.xml" # output XML file
factor = 1.5                  # multiply dmin/dmax by this amount, output rounded up to nearest whole number

tree = ET.parse(xml_file)
root = tree.getroot()

for zone in root.findall(".//zone"):
    if "dmin" in zone.attrib:
        original = float(zone.get("dmin"))
        new_value = math.ceil(original * factor)
        zone.set("dmin", str(new_value))

    if "dmax" in zone.attrib:
        original = float(zone.get("dmax"))
        new_value = math.ceil(original * factor)
        zone.set("dmax", str(new_value))

tree.write(output_file)
print("Done. Updated file saved as:", output_file)
