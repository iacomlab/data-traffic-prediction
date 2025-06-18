import ast


## Hay demasiados tipos de establecimientos para pintar un icono al marcador por tipo. Dejar por si acaso
def get_icon_from_stablisment_marker(tags_type: str) -> str:
    tag_to_icon = {
        "cafe": "iconoRestaurante", "bar": "iconoRestaurante", "restaurant": "iconoRestaurante",  # Icono de bar
        "spa": "iconoSalud", "gym": "iconoSalud", "health": "iconoSalud",  # Icono de salud
        "hair_care": "iconoBelleza",  # Icono de belleza
        "university": "iconoFormacion", "school": "iconoFormacion",  # Icono de formación
        "grocery_or_supermarket": "iconoFood", "store": "iconoFood", "food": "iconoFood",  # Icono de food
        "real_estate_agency": "iconoEconomia", "finance": "iconoEconomia", "general_contractor": "iconoEconomia",
        # Icono de economía
        "tourist_attraction": "iconoTurismo"  # Icono de turismo
    }

    try:
        tags = ast.literal_eval(tags_type.strip())
        if isinstance(tags, list):
            for tag in tags:
                tag = tag.strip("'")  # Elimina posibles comillas extra en los elementos
                if tag in tag_to_icon:
                    return tag_to_icon[tag] + ".png"
    except (SyntaxError, ValueError):
        pass

    return "iconoDesconocido"  # Devuelve iconoDesconocido si no encuentra coincidencia
