def remove_duplicate_lines(input_file, output_file=None):
    """
    Lee un archivo de texto y elimina todas las líneas duplicadas.
    
    Args:
        input_file: Ruta del archivo de entrada
        output_file: Ruta del archivo de salida (opcional). 
                     Si no se proporciona, sobrescribe el archivo original.
    """
    try:
        # Leer todas las líneas del archivo
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Eliminar duplicados manteniendo el orden
        seen = set()
        unique_lines = []
        
        for line in lines:
            if line not in seen:
                seen.add(line)
                unique_lines.append(line)
        
        # Determinar archivo de salida
        if output_file is None:
            output_file = input_file
        
        # Escribir líneas únicas al archivo
        with open(output_file, 'w', encoding='utf-8') as f:
            f.writelines(unique_lines)
        
        # Reportar resultados
        duplicates_removed = len(lines) - len(unique_lines)
        print(f"Archivo procesado: {input_file}")
        print(f"Líneas originales: {len(lines)}")
        print(f"Líneas únicas: {len(unique_lines)}")
        print(f"Duplicados eliminados: {duplicates_removed}")
        print(f"Archivo guardado en: {output_file}")
        
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{input_file}'")
    except Exception as e:
        print(f"Error al procesar el archivo: {e}")


# Ejemplo de uso
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Uso: python script.py <archivo_entrada> [archivo_salida]")
        print("\nEjemplo 1 (sobrescribir original):")
        print("  python script.py mi_archivo.txt")
        print("\nEjemplo 2 (crear nuevo archivo):")
        print("  python script.py mi_archivo.txt archivo_limpio.txt")
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
        remove_duplicate_lines(input_file, output_file)