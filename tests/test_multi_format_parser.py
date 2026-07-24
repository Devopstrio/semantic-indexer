from src.parsers.multi_format_parser import MultiFormatParser

def test_parser_valid():
    parser = MultiFormatParser()
    res = parser.parse_document("doc.pdf", "pdf", "Sample text content")
    assert res["status"] == "PARSED"
    assert res["file_format"] == "pdf"

def test_parser_invalid():
    parser = MultiFormatParser()
    res = parser.parse_document("file.xyz", "xyz", "Sample text")
    assert res["status"] == "ERROR"
