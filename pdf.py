from pypdf import PdfWriter
merger=PdfWriter()
merger.append("file1.pdf")
merger.append("file2.pdf")
merger.write("merged.pdf")
