import fitz
import os
from pathlib import Path

def extraer_imagenes_pdf(ruta_pdf, carpeta_salida="imagenes_extraidas"):
    # crear la carpeta de salida si no existe
    Path(carpeta_salida).mkdir(parents=True, exist_ok=True)
    
    pdf = fitz.open(ruta_pdf)
    contador_imagenes = 0
    
    print(f"Procesando PDF: {ruta_pdf}")
    print(f"Total de páginas: {len(pdf)}")
    
    # recorrer paginas
    for num_pagina in range(len(pdf)):
        pagina = pdf[num_pagina]
        lista_imagenes = pagina.get_images(full=True)
        
        print(f"\nPágina {num_pagina + 1}: {len(lista_imagenes)} imagen(es) encontrada(s)")
        
        # extraer imagenes
        for idx_imagen, img in enumerate(lista_imagenes):
            xref = img[0] 

            img_base = pdf.extract_image(xref)
            img_bytes = img_base["image"]
            img_ext = img_base["ext"]  #extension
            
            # darle nombre al archivo
            nombre_imagen = f"pagina{num_pagina + 1}_imagen{idx_imagen + 1}.{img_ext}"
            ruta_imagen = os.path.join(carpeta_salida, nombre_imagen)
            
            # guardar la imagen
            with open(ruta_imagen, "wb") as f:
                f.write(img_bytes)
            
            contador_imagenes += 1
            print(f"  ✓ Guardada: {nombre_imagen} ({img_base['width']}x{img_base['height']} px)")
    
    pdf.close()
    
    print(f"\n{'='*50}")
    print(f"Total de imágenes extraídas: {contador_imagenes}")
    print(f"Guardadas en: {carpeta_salida}/")
    
    return contador_imagenes


if __name__ == "__main__":
    archivo_pdf = "image-extractor/ruta_archivo.pdf" 
    carpeta_destino = "imagenes_extraidas"
    
    if os.path.exists(archivo_pdf):
        extraer_imagenes_pdf(archivo_pdf, carpeta_destino)
    else:
        print(f"Error: No se encontró el archivo '{archivo_pdf}'")
        print("Por favor verficar que el archivo esté en la ruta correcta.")