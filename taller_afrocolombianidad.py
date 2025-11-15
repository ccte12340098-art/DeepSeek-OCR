#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Taller Resuelto: Afrocolombianidad
==================================

Este taller proporciona una introducción completa a la Afrocolombianidad,
incluyendo aspectos históricos, culturales y sociales de la población
afrodescendiente en Colombia.
"""

def mostrar_introduccion():
    """
    Muestra la introducción al tema de la Afrocolombianidad
    """
    print("=" * 60)
    print("TALLER RESUELTO: AFROCOLOMBIANIDAD")
    print("=" * 60)
    print()
    print("¿Qué es la Afrocolombianidad?")
    print("-" * 30)
    print("La Afrocolombianidad se refiere a la identidad, cultura, historia")
    print("y contribuciones de la población afrodescendiente en Colombia.")
    print("Representa aproximadamente el 9-10% de la población colombiana")
    print("y es fundamental para entender la diversidad cultural del país.")
    print()
    print("Importancia:")
    print("- Contribuciones culturales únicas (música, danza, gastronomía)")
    print("- Historia de resistencia y lucha por derechos")
    print("- Diversidad étnica y cultural del país")
    print("- Reconocimiento constitucional (Ley 70 de 1993)")
    print()

def mostrar_historia():
    """
    Presenta el contexto histórico de la Afrocolombianidad
    """
    print("HISTORIA DE LA AFROCOLOMBIANIDAD")
    print("=" * 40)
    print()
    print("1. Período Colonial (siglos XVI-XVIII):")
    print("   - Llegada de africanos como esclavos")
    print("   - Trabajo en minas, plantaciones y construcción")
    print("   - Resistencia y formación de comunidades")
    print()
    print("2. Independencia y siglo XIX:")
    print("   - Participación en guerras de independencia")
    print("   - Abolición de la esclavitud (1851)")
    print("   - Formación de comunidades libres")
    print()
    print("3. Siglo XX:")
    print("   - Migraciones internas y urbanización")
    print("   - Movimientos sociales y políticos")
    print("   - Reconocimiento constitucional (1991)")
    print()
    print("4. Siglo XXI:")
    print("   - Ley 70 de 1993: Derechos territoriales")
    print("   - Reparación histórica y justicia")
    print("   - Desarrollo sostenible en territorios colectivos")
    print()

def mostrar_cultura():
    """
    Muestra las contribuciones culturales afrocolombianas
    """
    print("CONTRIBUCIONES CULTURALES")
    print("=" * 30)
    print()
    print("Música:")
    print("- Currulao: Ritmo tradicional del Pacífico")
    print("- Champeta: Música urbana de Cartagena")
    print("- Bullerengue: Expresión cultural del Caribe")
    print()
    print("Danza:")
    print("- Mapalé: Danza guerrera del Pacífico")
    print("- Arrullo: Danza de cuna afrocolombiana")
    print("- Son de Negro: Danza del Valle del Cauca")
    print()
    print("Gastronomía:")
    print("- Sancocho: Plato típico del Pacífico")
    print("- Mondongo: Guiso tradicional")
    print("- Arroz con coco: Acompañamiento típico")
    print()
    print("Artesanías:")
    print("- Tejidos en fique y lana")
    print("- Cerámica y alfarería")
    print("- Artesanía en madera y fibra")
    print()

def quiz_afrocolombianidad():
    """
    Implementa un quiz resuelto sobre Afrocolombianidad
    """
    print("QUIZ RESUELTO: AFROCOLOMBIANIDAD")
    print("=" * 40)
    print()

    preguntas = [
        {
            "pregunta": "¿Cuál es el porcentaje aproximado de población afrodescendiente en Colombia?",
            "opciones": ["a) 5-6%", "b) 9-10%", "c) 15-20%", "d) 25-30%"],
            "respuesta_correcta": "b",
            "explicacion": "La población afrodescendiente representa aproximadamente el 9-10% de la población total de Colombia."
        },
        {
            "pregunta": "¿En qué año se promulgó la Ley 70 que reconoce derechos territoriales a las comunidades afrocolombianas?",
            "opciones": ["a) 1985", "b) 1991", "c) 1993", "d) 1995"],
            "respuesta_correcta": "c",
            "explicacion": "La Ley 70 de 1993 reconoce los derechos territoriales y étnicos de las comunidades afrocolombianas."
        },
        {
            "pregunta": "¿Cuál de estos ritmos musicales NO es de origen afrocolombiano?",
            "opciones": ["a) Currulao", "b) Champeta", "c) Vallenato", "d) Bullerengue"],
            "respuesta_correcta": "c",
            "explicacion": "El vallenato es un ritmo musical típico de la región Caribe, pero no específicamente afrocolombiano, mientras que los otros sí lo son."
        },
        {
            "pregunta": "¿Qué región colombiana tiene la mayor concentración de población afrodescendiente?",
            "opciones": ["a) Andes", "b) Pacífico", "c) Llanos Orientales", "d) Amazonía"],
            "respuesta_correcta": "b",
            "explicacion": "La región del Pacífico colombiano tiene la mayor concentración de población afrodescendiente en el país."
        },
        {
            "pregunta": "¿Cuál fue el primer departamento en declarar su autonomía étnica afrocolombiana?",
            "opciones": ["a) Chocó", "b) Cauca", "c) Nariño", "d) Valle del Cauca"],
            "respuesta_correcta": "a",
            "explicacion": "El departamento del Chocó fue el primero en declarar su autonomía étnica afrocolombiana."
        }
    ]

    puntaje = 0

    for i, pregunta in enumerate(preguntas, 1):
        print(f"Pregunta {i}: {pregunta['pregunta']}")
        for opcion in pregunta['opciones']:
            print(f"  {opcion}")
        print()

        respuesta_usuario = input("Tu respuesta (a/b/c/d): ").lower().strip()

        if respuesta_usuario == pregunta['respuesta_correcta']:
            print("¡Correcto!")
            puntaje += 1
        else:
            print(f"Incorrecto. La respuesta correcta es: {pregunta['respuesta_correcta'].upper()}")

        print(f"Explicación: {pregunta['explicacion']}")
        print("-" * 50)
        print()

    print(f"Resultado final: {puntaje}/{len(preguntas)} respuestas correctas")

    if puntaje == len(preguntas):
        print("¡Excelente! Has demostrado un buen conocimiento sobre la Afrocolombianidad.")
    elif puntaje >= len(preguntas) * 0.7:
        print("¡Muy bien! Tienes un conocimiento sólido sobre el tema.")
    else:
        print("Puedes mejorar tu conocimiento. Te recomendamos estudiar más sobre la Afrocolombianidad.")

def menu_principal():
    """
    Muestra el menú principal del taller
    """
    while True:
        print("MENÚ DEL TALLER")
        print("=" * 20)
        print("1. Introducción")
        print("2. Historia")
        print("3. Contribuciones Culturales")
        print("4. Quiz Interactivo")
        print("5. Salir")
        print()

        opcion = input("Selecciona una opción (1-5): ").strip()

        if opcion == "1":
            mostrar_introduccion()
        elif opcion == "2":
            mostrar_historia()
        elif opcion == "3":
            mostrar_cultura()
        elif opcion == "4":
            quiz_afrocolombianidad()
        elif opcion == "5":
            print("¡Gracias por participar en el taller!")
            print("Esperamos que hayas aprendido sobre la rica Afrocolombianidad.")
            break
        else:
            print("Opción no válida. Por favor, selecciona una opción del 1 al 5.")
        print()

def main():
    """
    Función principal del programa
    """
    mostrar_introduccion()
    input("Presiona Enter para continuar al menú principal...")
    print()
    menu_principal()

if __name__ == "__main__":
    main()