"""PoB (Path of Building) code/XML conversion utilities."""

import base64
import zlib


class POBConverter:
    """Handles encoding and decoding of Path of Building codes."""

    @staticmethod
    def code_to_xml(code: str) -> str:
        """
        Convert a PoB code to XML string.

        Args:
            code: URL-safe Base64 encoded PoB code

        Returns:
            XML string representation of the build

        Raises:
            ValueError: If the code cannot be decoded
        """
        try:
            # Step 1: undo URL-safe mapping
            b64 = code.replace("-", "+").replace("_", "/")
            # Step 2: add padding if missing
            padding = (-len(b64)) % 4
            if padding:
                b64 += "=" * padding
            # Step 3: base64 decode
            compressed = base64.b64decode(b64)
            # Step 4: inflate (zlib/deflate)
            xml_bytes = zlib.decompress(compressed)
            return xml_bytes.decode("utf-8")
        except Exception as e:
            raise ValueError(f"Failed to decode PoB code: {e}")

    @staticmethod
    def xml_to_code(xml: str) -> str:
        """
        Convert XML to a PoB code.

        Args:
            xml: XML string representation of the build

        Returns:
            URL-safe Base64 encoded PoB code

        Raises:
            ValueError: If the XML cannot be encoded
        """
        try:
            compressed = zlib.compress(xml.encode("utf-8"))
            b64 = base64.b64encode(compressed).decode("ascii")
            return b64.replace("+", "-").replace("/", "_").rstrip("=")
        except Exception as e:
            raise ValueError(f"Failed to encode XML to PoB code: {e}")

    def save_xml_to_file(self, xml: str, filepath: str) -> None:
        """
        Save XML to a file.

        Args:
            xml: XML content
            filepath: Path to save the file to

        Raises:
            IOError: If file cannot be written
        """
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(xml)
        except IOError as e:
            raise IOError(f"Failed to save XML to {filepath}: {e}")

    def load_xml_from_file(self, filepath: str) -> str:
        """
        Load XML from a file.

        Args:
            filepath: Path to the XML file

        Returns:
            XML content

        Raises:
            IOError: If file cannot be read
        """
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return f.read()
        except IOError as e:
            raise IOError(f"Failed to load XML from {filepath}: {e}")
