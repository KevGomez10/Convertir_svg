import cairosvg
import os
from PyPDF2 import PdfMerger

# Ruta a la carpeta que contiene los archivos SVG
folder_path = "C:\\Users\\Kevin Gomez\\Documents\\descarga_revistas\\MEXICO"  # Cambia esto a la ruta de tu carpeta

# Obtener una lista de todos los archivos .svg en la carpeta
svg_files = [f for f in os.listdir(folder_path) if f.endswith('.svg')]

# Convertir cada archivo SVG a PDF
pdf_files = []
for svg in svg_files:
    svg_path = os.path.join(folder_path, svg)  # Ruta completa al archivo SVG
    pdf_output = svg.replace(".svg", ".pdf")
    pdf_output_path = os.path.join(folder_path, pdf_output)  # Ruta completa para guardar el PDF
    
    # Convertir SVG a PDF
    cairosvg.svg2pdf(url=svg_path, write_to=pdf_output_path)
    pdf_files.append(pdf_output_path)

# Combinar los PDFs en uno solo
merger = PdfMerger()
for pdf in pdf_files:
    merger.append(pdf)

# Guardar el PDF final
output_pdf_path = os.path.join(folder_path, "output.pdf")
merger.write(output_pdf_path)
merger.close()

print(f"El archivo PDF final se ha guardado en: {output_pdf_path}")
