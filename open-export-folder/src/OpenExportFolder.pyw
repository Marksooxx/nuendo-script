import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit(1)

xml_path = Path(sys.argv[1])
if not xml_path.exists():
    sys.exit(1)

tree = ET.parse(xml_path)
file_path = tree.find('.//Track/Path')

if file_path is not None and Path(file_path.text).exists():
    subprocess.Popen(['explorer', '/select,', file_path.text])
elif file_path is not None:
    folder = Path(file_path.text).parent
    if folder.exists():
        subprocess.Popen(['explorer', str(folder)])
