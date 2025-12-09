import csv
import os

import requests
import json
import unicodedata
from typing import Any

class YGOCardFetcher:
    def __init__(self, archivo_local=None):
        self.cartas_data = []
        if archivo_local:
            self.cargar_datos_locales(archivo_local)

    def _normalize(self, s: str) -> str:
        if not s:
            return ""
        s = s.lower()
        s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
        for q in ['"', "'", '’', '‘', '“', '”']:
            s = s.replace(q, '')
        return s.strip()

    def cargar_datos_locales(self, ruta):
        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                self.cartas_data = json.load(f)
            print(f"Cartas cargadas: {len(self.cartas_data)}")
        except Exception as e:
            print(f"Error cargando JSON: {e}")
            self.cartas_data = []

    def buscar_carta(self, nombre, idioma='en'):
        if not self.cartas_data:
            return None

        query = self._normalize(nombre)

        # Exacta
        for carta in self.cartas_data:
            texto = carta.get("text", {}).get(idioma, {})
            nombre_real = texto.get("name", "")
            if self._normalize(nombre_real) == query:
                return self._extraer(carta, idioma)

        # Parcial
        for carta in self.cartas_data:
            texto = carta.get("text", {}).get(idioma, {})
            nombre_real = texto.get("name", "")
            if query in self._normalize(nombre_real):
                return self._extraer(carta, idioma)

        return None

    # Helper: devuelve el primer valor no-None de keys dentro del objeto
    def _first_not_none(self, obj: dict, keys: list) -> Any:
        for k in keys:
            if isinstance(obj, dict) and k in obj:
                val = obj.get(k)
                if val is not None:
                    return val
        return None

    def _extract_field_from_variants(self, carta: dict, candidate_paths: list, field_names: list):
        """
        Busca field_names en los distintos candidate_paths (cada path es dict o la propia carta)
        candidate_paths: lista de dicts para revisar (por ejemplo [carta.get('monster', {}), carta])
        field_names: lista de posibles nombres de campo a probar: ej ['atk','attack']
        """
        for path in candidate_paths:
            if not isinstance(path, dict):
                continue
            val = self._first_not_none(path, field_names)
            if val is not None:
                return val
        return None
    

    def guardar_csv(self, info, archivo_csv="/home/diegono/Documents/VI/IA/minimax_ygofm/res/info/cartas.csv"):
    
        # Obtener nombre del archivo de la imagen a partir de la URL
        nombre_imagen = "N/A"
        nombre_imagen = f"/home/diegono/Documents/VI/IA/minimax_ygofm/res/art{info.get('nombre', 'N/A')}__art.jpg"

        fila = [
            info.get("nombre", "N/A"),
            info.get("ataque", "N/A"),
            info.get("defensa", "N/A"),
            info.get("atributo", "N/A"),
            info.get("tipo", "N/A"),
            nombre_imagen
        ]

        # Crear archivo si no existe, escribir encabezados
        archivo_nuevo = not os.path.exists(archivo_csv)

        with open(archivo_csv, "a", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            if archivo_nuevo:
                writer.writerow(["nombre", "ataque", "defensa", "atributo", "tipo", "imagen"])
            writer.writerow(fila)


    def _extraer(self, carta, idioma='en', debug=False):
        texto = carta.get("text", {}).get(idioma, {})

        info = {
            "nombre": texto.get("name", "N/A")
        }

        # Construir candidatos donde buscar stats: primero el objeto 'monster' si existe, luego la carta raiz
        candidates = []
        if isinstance(carta.get("monster"), dict):
            candidates.append(carta.get("monster"))
        candidates.append(carta)  # algunos dump ponen atk/def en top-level

        # Nombres posibles de campo (por compatibilidad)
        atk_names = ["atk", "attack", "atkValue"]
        def_names = ["def", "defense", "defence", "defValue"]
        attr_names = ["attribute", "attr"]
        type_names = ["monsterType", "type", "types", "race"]

        # Extraer respetando 0 como válido
        atk_val = self._extract_field_from_variants(carta, candidates, atk_names)
        def_val = self._extract_field_from_variants(carta, candidates, def_names)
        attr_val = self._extract_field_from_variants(carta, candidates, attr_names)
        type_val = self._extract_field_from_variants(carta, candidates, type_names)

        # Si la carta explícitamente no es monstruo, forzar N/A (opcional)
        card_type = carta.get("cardType", "").lower()
        if card_type and card_type != "monster":
            # No es monstruo → no aplican stats
            atk_val = None
            def_val = None
            attr_val = None
            type_val = None

        # Formatear: mantener números (incluyendo 0), convertir None => "N/A"
        info["ataque"] = atk_val if atk_val is not None else "N/A"
        info["defensa"] = def_val if def_val is not None else "N/A"
        info["atributo"] = attr_val if attr_val is not None else "N/A"
        info["tipo"] = type_val if type_val is not None else "N/A"

        # Solo arte cropped
        if "images" in carta and isinstance(carta["images"], list) and len(carta["images"]) > 0:
            info["arte"] = carta["images"][0].get("art", "N/A")
        else:
            info["arte"] = "N/A"

        if debug:
            print("DEBUG: card_type:", card_type)
            print("DEBUG: monster_object:", carta.get("monster"))
            print("DEBUG: top_level_keys:", {k: carta.get(k) for k in ["atk","def","attribute","monsterType","type","race"]})
            print("DEBUG: resolved:", {"atk": info["ataque"], "def": info["defensa"], "attr": info["atributo"], "type": info["tipo"]})

        self.guardar_csv(info)
        return info

    def descargar_arte(self, url, nombre_archivo):
        if url == "N/A":
            print("No hay arte disponible.")
            return False
        try:
            r = requests.get(url)
            if r.status_code == 200:
                with open(nombre_archivo, "wb") as f:
                    f.write(r.content)
                print(f"Arte descargado: {nombre_archivo}")
                return True
            else:
                print("Error HTTP:", r.status_code)
                return False
        except Exception as e:
            print("Error:", e)
            return False


def load_names_from_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


if __name__ == "__main__":
    fetcher = YGOCardFetcher(archivo_local="/home/diegono/Documents/VI/IA/minimax_ygofm/res/agregated/cards.json")
    
    carta_nombre = load_names_from_txt("/home/diegono/Documents/VI/IA/minimax_ygofm/res/cardlist.txt")
    
    for nombre in carta_nombre:
    
        carta_info = fetcher.buscar_carta(nombre, idioma='en')
        if carta_info:
            print("Carta encontrada:")
            for k, v in carta_info.items():
                print(f"{k}: {v}")
            fetcher.descargar_arte(carta_info["arte"], f"/home/diegono/Documents/VI/IA/minimax_ygofm/res/art{nombre}__art.jpg")
        else:
            print("Carta no encontrada.")