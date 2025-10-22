# PDF Image Extractor

Script en Python para extraer todas las imágenes de archivos PDF de forma rápida y sencilla.

## Características

- Extrae todas las imágenes de un PDF
- Preserva la calidad y formato original (PNG, JPG, etc.)
- Organiza las imágenes por página

## Requisitos

- Python 3.6 o superior
- PyMuPDF (fitz)

## Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/tu-usuario/pdf-image-extractor.git
cd pdf-image-extractor
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

### Uso básico

Edita la ruta del archivo PDF en el script y ejecuta:

```bash
python extractor.py
```

### Uso avanzado (pasando argumentos)

```bash
python extractor.py ruta/al/archivo.pdf carpeta_salida
```

Si no especificas la carpeta de salida, se creará una carpeta llamada `imagenes_extraidas` por defecto.

## Estructura del proyecto

```
pdf-image-extractor/
│
├── extractor.py          # Script principal
├── requirements.txt      # Dependencias
├── README.md            # Este archivo
└── .gitignore           # Archivos ignorados por git
```

## Ejemplo de salida

```
Procesando PDF: documento.pdf
Total de páginas: 5

Página 1: 2 imagen(es) encontrada(s)
  ✓ Guardada: pagina1_imagen1.png (1920x1080 px)
  ✓ Guardada: pagina1_imagen2.jpg (800x600 px)

Página 2: 1 imagen(es) encontrada(s)
  ✓ Guardada: pagina2_imagen1.png (1024x768 px)

==================================================
Total de imágenes extraídas: 3
Guardadas en: imagenes_extraidas/
```

## Tecnologías utilizadas

- [PyMuPDF](https://pymupdf.readthedocs.io/) - Biblioteca para manipular archivos PDF
