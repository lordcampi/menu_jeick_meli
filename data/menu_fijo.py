"""
Menú fijo de 15 días para Jeick y Melis (V2).
Generado automáticamente.
"""
from data.recetas import (
    desayuno, almuerzo, cena, info_nutri, ing,
    # Desayunos
albondigas_en_salsa_y_pure_de_papa,
    alitas_bbq_y_papas_a_la_francesa_y_bastones_de_apio_o_zanahoria,
    arroz_chaufa_de_pollo,
    arroz_con_pollo_con_zanahoria_pimenton_y_trozos_de_pechuga,
    burrito_de_carne_asada,
    burrito_de_pollo_con_queso,
    carne_de_cerdo_asada_y_papa_criolla_y_zucchini_salteado,
    carne_de_res_asada_y_arroz_y_platano_maduro,
    chicharron_crocante_y_patacon_de_platano_verde_y_pico_de_gallo,
    chorizos_con_pan,
    costilla_bbq_y_papas_a_la_francesa_y_coleslaw_ligera,
    empanadas_de_carne,
    empanadas_de_pollo,
    empanadas_de_queso,
    hamburguesa_clasica_con_papas_a_la_francesa,
    higado_encebollado_y_arroz_y_platano_maduro,
    lasana_de_carne_y_ensalada_caprese,
    muslos_de_pollo_al_horno_y_papa_criolla_dorada_y_calabacin_y_pimenton_salteados,
    pandebonos,
    pasta_corta_con_carne_de_cerdo_y_calabacin,
    pasta_larga_con_carne_desmechada_pimenton_y_queso,
    pechuga_asada_y_papas_a_la_francesa_y_ensalada_cesar_sencilla,
    perro_caliente,
    salchichas_a_la_plancha_con_arepa,
    sandwich_de_pollo_con_queso_mozzarella,
    sandwich_de_queso_tomate_y_aguacate,
    tortas_de_carne_con_arepa_y_coleslaw_clasica,
    tortilla_de_patatas,
    wrap_de_carne_desmechada_con_pimenton,
    wrap_de_pollo_con_lechuga_tomate_y_queso,
    yogur_griego_con_banano_y_mango_y_chocolate,
    yogur_griego_con_banano_y_manzana_y_milo,
    yogur_griego_con_banano_y_papaya_y_chocolate,
    yogur_griego_con_banano_y_pina_y_cafe,
    yogur_griego_con_banano_y_uva_y_cafe,
    yogur_griego_con_manzana_y_mango_y_chocolate,
    yogur_griego_con_papaya_y_mango_y_milo,
    yogur_griego_con_papaya_y_manzana_y_cafe,
    yogur_griego_con_papaya_y_uva_y_chocolate,
    yogur_griego_con_pina_y_mango_y_milo,
    yogur_griego_con_pina_y_manzana_y_cafe,
    yogur_griego_con_pina_y_uva_y_chocolate,
    yogur_griego_con_uva_y_mango_y_milo,
    yogur_griego_con_manzana_y_uva_y_waffles_con_miel_y_cafe,
    yogur_griego_con_pina_y_papaya_y_waffles_con_miel_y_milo,
)

DIAS_PLAN = 15

MENU_FIJO = [
    {
        "dia": 1,
        "desayuno": {
            "nombre": "Yogur griego con Banano y Piña + Café",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "banano": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pina": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_campesino": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cafe": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Banano y 50g de Piña picados.", "Para Melissa: 1 arepa de 100g con 30g de queso campesino.", "Para Jeisson: 1 tajada de pan de 30g con 20g de queso mozzarella.", "Preparar 2 tazas de Café (250ml c/u) con 15g de Café y leche caliente."],
            "informacion_nutricional": {"calorias": 490, "proteinas": 20, "carbohidratos": 65, "grasas": 16, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Carne de res asada + arroz + ensalada verde",
            "ingredientes": {
                "carne_res": {
                                "cantidad": 300,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arroz": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "lechuga": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "espinacas": {
                                "cantidad": 40,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pepino": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aguacate": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomates_cherry": {
                                "cantidad": 60,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_oliva": {
                                "cantidad": 20,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "limon": {
                                "cantidad": 10,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "cebolla_larga": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "agua": {
                                "cantidad": 160,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Sazonar la carne de res con sal, pimienta y ajo machacado.", "Asar la carne en un sartén con 10ml de aceite de oliva, 5 min por lado.", "En otra olla, sofreír cebolla larga en 10ml de aceite de oliva, agregar arroz y agua (160ml). Cocer 15 min.", "Lavar y cortar lechuga y espinacas. Cortar pepino en rodajas, aguacate en cubos y tomates cherry por la mitad.", "Mezclar todos los vegetales. Aliñar con jugo de limón, sal y pimienta.", "Servir la carne en tiras con el arroz y la ensalada verde."],
            "informacion_nutricional": {"calorias": 760, "proteinas": 50, "carbohidratos": 70, "grasas": 28, "fibra": 8},
            "tiempo_preparacion": "35 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Sándwich de pollo con queso mozzarella",
            "ingredientes": {
                "pan_tajado": {
                                "cantidad": 120,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pollo_desmechado": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 40,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "lechuga": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mayonesa": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Hervir el pollo con cebolla, ajo y sal hasta que esté cocido. Desmechar.", "Tostar ligeramente el pan tajado.", "Armar el sándwich: pan, mayonesa, pollo desmechado, queso mozzarella, tomate en rodajas y lechuga.", "Servir inmediatamente."],
            "informacion_nutricional": {"calorias": 520, "proteinas": 38, "carbohidratos": 45, "grasas": 18, "fibra": 3},
            "tiempo_preparacion": "20 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1770,
            "proteinas_totales": 108,
            "carbohidratos_totales": 180,
            "grasas_totales": 62,
            "fibra_total": 15
},
    },
    {
        "dia": 2,
        "desayuno": {
            "nombre": "Yogur griego con Banano y Papaya + Chocolate",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "banano": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papaya": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "huevo": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla_larga": {
                                "cantidad": 10,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 5,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_doble_crema": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "chocolate_pastilla": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Banano y 50g de Papaya picados.", "Para Melissa: 1 arepa de 100g con huevo perico (huevo revuelto con tomate, cebolla larga y sal).", "Para Jeisson: 1 tajada de pan de 30g con 20g de queso doble crema.", "Preparar 2 tazas de Chocolate (250ml c/u) con 15g de Chocolate y leche caliente."],
            "informacion_nutricional": {"calorias": 500, "proteinas": 21, "carbohidratos": 65, "grasas": 18, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Pechuga asada + papas a la francesa + ensalada César sencilla",
            "ingredientes": {
                "pechuga_pollo": {
                                "cantidad": 300,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papa_francesa": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "lechuga": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "crutones": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_parmesano": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "salsa_cesar": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 40,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "ajo_polvo": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "paprika": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Sazonar la pechuga con sal, pimienta, ajo en polvo y paprika.", "Asar la pechuga en un sartén con 15ml de aceite, 6-7 min por lado.", "Freír las papas a la francesa en 25ml de aceite caliente hasta dorar. Escurrir.", "Lavar y cortar la lechuga. Mezclar con crutones, parmesano y salsa César.", "Servir la pechuga fileteada con las papas y la ensalada."],
            "informacion_nutricional": {"calorias": 720, "proteinas": 55, "carbohidratos": 45, "grasas": 32, "fibra": 4},
            "tiempo_preparacion": "30 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Empanadas de carne",
            "ingredientes": {
                "masa_empanadas": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "carne_molida": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papa_pastusa": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 50,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "tomate": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "comino": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "color": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Preparar el guiso: sofreír cebolla y tomate picados con ajo, comino, color y sal.", "Agregar la carne molida y la papa en cubos pequeños. Cocer hasta que la papa esté blanda.", "Rellenar los discos de masa con el guiso. Cerrar y sellar los bordes.", "Freír las empanadas en aceite caliente hasta dorar por ambos lados.", "Escurrir en papel absorbente y servir."],
            "informacion_nutricional": {"calorias": 580, "proteinas": 28, "carbohidratos": 45, "grasas": 30, "fibra": 3},
            "tiempo_preparacion": "30 min",
            "dificultad": "Media",
        },
        "resumen_nutricional": {
            "calorias_totales": 1800,
            "proteinas_totales": 104,
            "carbohidratos_totales": 155,
            "grasas_totales": 80,
            "fibra_total": 11
},
    },
    {
        "dia": 3,
        "desayuno": {
            "nombre": "Yogur griego con Banano y Manzana + Milo",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "banano": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "manzana": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "milo": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Banano y 50g de Manzana picados.", "Para Melissa: 1 arepa de 100g con 30g de queso mozzarella.", "Para Jeisson: 1 tajada de pan de 30g con migote (remojar el pan en el Milo caliente).", "Preparar 2 tazas de Milo (250ml c/u) con 15g de Milo y leche caliente."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 19, "carbohidratos": 65, "grasas": 15, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Albóndigas en salsa + puré de papa",
            "ingredientes": {
                "carne_molida": {
                                "cantidad": 300,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papa_pastusa": {
                                "cantidad": 300,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 30,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "mantequilla": {
                                "cantidad": 10,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "miga_pan": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "huevo": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 15,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Mezclar la carne molida con miga de pan, huevo, ajo picado, sal y pimienta. Formar albóndigas.", "Dorar las albóndigas en aceite vegetal. Reservar.", "Licuar tomate con cebolla y un poco de agua para la salsa.", "Verter la salsa sobre las albóndigas y cocer a fuego bajo 15 min.", "Pelar y hervir las papas hasta blandas. Hacer puré con leche y mantequilla.", "Servir las albóndigas con la salsa y el puré de papa."],
            "informacion_nutricional": {"calorias": 750, "proteinas": 48, "carbohidratos": 55, "grasas": 35, "fibra": 5},
            "tiempo_preparacion": "40 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Wrap de pollo con lechuga, tomate y queso",
            "ingredientes": {
                "tortilla_grande": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pollo_desmechado": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "lechuga": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 60,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 40,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 10,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "ajo_polvo": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Calentar el pollo desmechado en un sartén con aceite, ajo en polvo, sal y pimienta.", "Calentar la tortilla grande en un sartén seco.", "Armar el wrap: tortilla, pollo, lechuga, tomate en rodajas y queso mozzarella.", "Enrollar firmemente, cortar por la mitad y servir."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 32, "carbohidratos": 35, "grasas": 22, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1710,
            "proteinas_totales": 99,
            "carbohidratos_totales": 155,
            "grasas_totales": 72,
            "fibra_total": 13
},
    },
    {
        "dia": 4,
        "desayuno": {
            "nombre": "Yogur griego con Banano y Uva + Café",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "banano": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "uva": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_costeno": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_campesino": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cafe": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Banano y 50g de Uva picados.", "Para Melissa: 1 arepa de 100g con 30g de queso costeño.", "Para Jeisson: 1 tajada de pan de 30g con 20g de queso campesino.", "Preparar 2 tazas de Café (250ml c/u) con 15g de Café y leche caliente."],
            "informacion_nutricional": {"calorias": 485, "proteinas": 20, "carbohidratos": 65, "grasas": 16, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Hígado encebollado + arroz + ensalada de pepino y tomate",
            "ingredientes": {
                "higado_res": {
                                "cantidad": 300,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arroz": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pepino": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "limon": {
                                "cantidad": 10,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "cebolla": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 25,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "ajo": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "comino": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "agua": {
                                "cantidad": 160,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Cortar el hígado en tiras. Sazonar con sal, pimienta, comino y ajo.", "En un sartén con aceite, saltear la cebolla en tiras hasta transparente.", "Agregar el hígado y cocer 5-7 min, moviendo constantemente.", "En otra olla, sofreír arroz con un poco de aceite, agregar agua (160ml) y cocer 15 min.", "Cortar pepino y tomate en rodajas. Aliñar con jugo de limón y sal.", "Servir el hígado encebollado con arroz y la ensalada de pepino y tomate."],
            "informacion_nutricional": {"calorias": 680, "proteinas": 50, "carbohidratos": 60, "grasas": 20, "fibra": 4},
            "tiempo_preparacion": "30 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Burrito de carne asada",
            "ingredientes": {
                "tortilla_grande": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "carne_res": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 25,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimenton": {
                                "cantidad": 25,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "salsa_bbq": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 10,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "paprika": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "comino": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Cortar la carne de res en tiras. Sazonar con sal, paprika y comino.", "Saltear la carne en aceite vegetal hasta dorar. Reservar.", "En el mismo sartén, saltear cebolla y pimentón en tiras.", "Calentar las tortillas. Armar los burritos: tortilla, carne, vegetales salteados y salsa BBQ.", "Enrollar y servir."],
            "informacion_nutricional": {"calorias": 520, "proteinas": 34, "carbohidratos": 38, "grasas": 24, "fibra": 3},
            "tiempo_preparacion": "20 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1685,
            "proteinas_totales": 104,
            "carbohidratos_totales": 163,
            "grasas_totales": 60,
            "fibra_total": 11
},
    },
    {
        "dia": 5,
        "desayuno": {
            "nombre": "Yogur griego con Banano y Mango + Chocolate",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "banano": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mango": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "huevo": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 5,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "chocolate_pastilla": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Banano y 50g de Mango picados.", "Para Melissa: 1 arepa de 100g con huevo revuelto (batir el huevo con sal, cocer en sartén con aceite).", "Para Jeisson: 1 tajada de pan de 30g con 20g de queso mozzarella.", "Preparar 2 tazas de Chocolate (250ml c/u) con 15g de Chocolate y leche caliente."],
            "informacion_nutricional": {"calorias": 495, "proteinas": 21, "carbohidratos": 65, "grasas": 18, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Muslos de pollo al horno + papa criolla dorada + calabacín y pimentón salteados",
            "ingredientes": {
                "muslo_pollo": {
                                "cantidad": 400,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papa_criolla": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "calabacin": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimenton": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_oliva": {
                                "cantidad": 20,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "tomillo": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Precalentar horno a 200°C.", "Sazonar los muslos de pollo con sal, pimienta, tomillo, ajo y aceite de oliva.", "Pelar y cortar las papas criollas en mitades. Sazonar con sal y aceite.", "Colocar pollo y papas en bandeja para horno. Hornear 30-35 min.", "Cortar calabacín y pimentón en tiras. Saltear en un sartén con aceite de oliva, sal y pimienta.", "Servir el pollo con las papas y los vegetales salteados."],
            "informacion_nutricional": {"calorias": 750, "proteinas": 52, "carbohidratos": 40, "grasas": 38, "fibra": 5},
            "tiempo_preparacion": "45 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Pandebonos",
            "ingredientes": {
                "pandebonos": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Precalentar el horno según las instrucciones del paquete de pandebonos.", "Colocar los pandebonos en una bandeja para horno.", "Hornear hasta que estén dorados y esponjosos.", "Servir calientes."],
            "informacion_nutricional": {"calorias": 420, "proteinas": 8, "carbohidratos": 50, "grasas": 20, "fibra": 2},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1665,
            "proteinas_totales": 81,
            "carbohidratos_totales": 155,
            "grasas_totales": 76,
            "fibra_total": 11
},
    },
    {
        "dia": 6,
        "desayuno": {
            "nombre": "Yogur griego con piña y papaya + Waffles con miel + Milo",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pina": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papaya": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "waffles": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "miel": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "milo": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de piña y 50g de papaya picados.", "Calentar los waffles y servir con miel o sirope.", "Nota: hoy no se usa arepa ni pan (desayuno especial de sábado).", "Preparar 2 tazas de Milo (250ml c/u) con 15g de Milo y leche caliente."],
            "informacion_nutricional": {"calorias": 520, "proteinas": 16, "carbohidratos": 75, "grasas": 18, "fibra": 3},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Chicharrón crocante + patacón de plátano verde + pico de gallo",
            "ingredientes": {
                "tocino": {
                                "cantidad": 250,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "platano_verde": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cilantro": {
                                "cantidad": 10,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "limon": {
                                "cantidad": 15,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "aceite_vegetal": {
                                "cantidad": 50,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "bicarbonato": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Cortar el tocino en trozos. Frotar con bicarbonato y sal. Reservar 10 min.", "Freír el tocino en una sartén a fuego medio hasta que esté crocante. Escurrir.", "Pelar el plátano verde y cortar en rodajas gruesas. Freír en aceite caliente.", "Aplastar cada rodaja con un pataconera o un plato para formar los patacones.", "Freír los patacones nuevamente hasta dorar. Escurrir y salar.", "Preparar pico de gallo: mezclar tomate, cebolla y cilantro picados con jugo de limón y sal.", "Servir el chicharrón con los patacones y el pico de gallo."],
            "informacion_nutricional": {"calorias": 820, "proteinas": 30, "carbohidratos": 45, "grasas": 58, "fibra": 3},
            "tiempo_preparacion": "35 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Perro caliente",
            "ingredientes": {
                "pan_perro": {
                                "cantidad": 120,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "salchichas": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ripio_papa": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "salsa_bbq": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mayonesa": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Hervir o asar las salchichas en un sartén con un poco de agua o aceite.", "Abrir el pan de perro caliente y calentar ligeramente.", "Colocar la salchicha en el pan. Agregar ripio de papa.", "Añadir salsa BBQ y mayonesa al gusto. Servir."],
            "informacion_nutricional": {"calorias": 450, "proteinas": 16, "carbohidratos": 40, "grasas": 24, "fibra": 1},
            "tiempo_preparacion": "10 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1790,
            "proteinas_totales": 62,
            "carbohidratos_totales": 160,
            "grasas_totales": 100,
            "fibra_total": 7
},
    },
    {
        "dia": 7,
        "desayuno": {
            "nombre": "Yogur griego con Piña y Manzana + Café",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pina": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "manzana": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_doble_crema": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cafe": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Piña y 50g de Manzana picados.", "Para Melissa: 1 arepa de 100g con 30g de queso doble crema.", "Para Jeisson: 1 tajada de pan de 30g con migote (remojar el pan en el Café caliente).", "Preparar 2 tazas de Café (250ml c/u) con 15g de Café y leche caliente."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 19, "carbohidratos": 65, "grasas": 15, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Arroz con pollo y verduras",
            "ingredientes": {
                "arroz": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pechuga_pollo": {
                                "cantidad": 250,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "zanahoria": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimenton": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "agua": {
                                "cantidad": 200,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "aceite_vegetal": {
                                "cantidad": 15,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "cebolla": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "color": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pasta_tomate": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Sofreír cebolla y ajo en aceite. Agregar la pechuga en cubos y dorar.", "Agregar arroz, zanahoria y pimentón picados. Mezclar.", "Añadir agua o caldo de pollo, pasta de tomate, color y sal.", "Cocer tapado 18-20 min hasta que el arroz esté listo.", "Servir caliente."],
            "informacion_nutricional": {"calorias": 680, "proteinas": 48, "carbohidratos": 70, "grasas": 18, "fibra": 4},
            "tiempo_preparacion": "35 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Hamburguesa clásica con papas a la francesa",
            "ingredientes": {
                "pan_hamburguesa": {
                                "cantidad": 120,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "carne_molida": {
                                "cantidad": 250,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papa_francesa": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "lechuga": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 30,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "mostaza": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo_polvo": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Sazonar la carne molida con sal, pimienta y ajo en polvo. Formar una hamburguesa.", "Freír o asar la hamburguesa en un sartén con aceite, 5-6 min por lado.", "Freír las papas a la francesa en aceite caliente hasta dorar. Escurrir.", "Armar la hamburguesa: pan, mostaza, lechuga, tomate en rodajas y la carne.", "Servir con las papas a la francesa."],
            "informacion_nutricional": {"calorias": 650, "proteinas": 38, "carbohidratos": 42, "grasas": 32, "fibra": 3},
            "tiempo_preparacion": "25 min",
            "dificultad": "Media",
        },
        "resumen_nutricional": {
            "calorias_totales": 1810,
            "proteinas_totales": 105,
            "carbohidratos_totales": 177,
            "grasas_totales": 65,
            "fibra_total": 11
},
    },
    {
        "dia": 8,
        "desayuno": {
            "nombre": "Yogur griego con Piña y Uva + Chocolate",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pina": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "uva": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_costeno": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "chocolate_pastilla": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Piña y 50g de Uva picados.", "Para Melissa: 1 arepa de 100g con 30g de queso mozzarella.", "Para Jeisson: 1 tajada de pan de 30g con 20g de queso costeño.", "Preparar 2 tazas de Chocolate (250ml c/u) con 15g de Chocolate y leche caliente."],
            "informacion_nutricional": {"calorias": 490, "proteinas": 20, "carbohidratos": 65, "grasas": 17, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Carne de cerdo asada + papa criolla + zucchini salteado",
            "ingredientes": {
                "carne_cerdo": {
                                "cantidad": 300,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papa_criolla": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "zucchini": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_oliva": {
                                "cantidad": 20,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "oregano": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "limon": {
                                "cantidad": 10,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Marinar la carne de cerdo con jugo de limón, ajo, orégano, sal y pimienta.", "Asar la carne en un sartén con aceite de oliva, 6-7 min por lado.", "Pelar y hervir o freír las papas criollas.", "Cortar el zucchini en rodajas y saltear en aceite de oliva con sal.", "Servir la carne con las papas y el zucchini."],
            "informacion_nutricional": {"calorias": 720, "proteinas": 48, "carbohidratos": 40, "grasas": 38, "fibra": 5},
            "tiempo_preparacion": "35 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Tortilla de patatas",
            "ingredientes": {
                "huevo": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papa_pastusa": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 30,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Pelar y cortar las papas en rodajas finas. Cortar la cebolla en juliana.", "Freír las papas y la cebolla en aceite vegetal hasta que estén blandas. Escurrir.", "Batir los huevos con sal. Mezclar con las papas y cebolla fritas.", "Verter la mezcla en un sartén con un poco de aceite. Cocer a fuego medio.", "Voltear la tortilla cuando esté dorada por un lado. Cocer por el otro lado.", "Servir caliente o a temperatura ambiente."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 22, "carbohidratos": 30, "grasas": 30, "fibra": 3},
            "tiempo_preparacion": "25 min",
            "dificultad": "Media",
        },
        "resumen_nutricional": {
            "calorias_totales": 1690,
            "proteinas_totales": 90,
            "carbohidratos_totales": 135,
            "grasas_totales": 85,
            "fibra_total": 12
},
    },
    {
        "dia": 9,
        "desayuno": {
            "nombre": "Yogur griego con Piña y Mango + Milo",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pina": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mango": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "huevo": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 5,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_campesino": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "milo": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Piña y 50g de Mango picados.", "Para Melissa: 1 arepa de 100g con huevo frito (freír el huevo en sartén con aceite y sal).", "Para Jeisson: 1 tajada de pan de 30g con 20g de queso campesino.", "Preparar 2 tazas de Milo (250ml c/u) con 15g de Milo y leche caliente."],
            "informacion_nutricional": {"calorias": 495, "proteinas": 21, "carbohidratos": 65, "grasas": 18, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Tortas de carne con arepa + coleslaw clásica",
            "ingredientes": {
                "carne_molida": {
                                "cantidad": 300,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "repollo": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "zanahoria": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "manzana": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mayonesa": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mostaza": {
                                "cantidad": 5,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "vinagre_blanco": {
                                "cantidad": 10,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "cebolla": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "comino": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 15,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Mezclar carne molida con cebolla rallada, ajo, comino y sal. Formar tortas.", "Freír o asar las tortas en aceite vegetal, 5 min por lado.", "Preparar coleslaw: mezclar repollo, zanahoria y manzana rallados.", "Agregar mayonesa, mostaza y vinagre. Mezclar bien.", "Servir las tortas de carne con arepa y coleslaw."],
            "informacion_nutricional": {"calorias": 720, "proteinas": 45, "carbohidratos": 55, "grasas": 32, "fibra": 6},
            "tiempo_preparacion": "30 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Chorizos con pan",
            "ingredientes": {
                "chorizo": {
                                "cantidad": 160,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 120,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Asar los chorizos en un sartén con un poco de agua o aceite hasta que estén cocidos.", "Cortar los chorizos en rodajas o servir enteros.", "Servir los chorizos con pan tajado o francés."],
            "informacion_nutricional": {"calorias": 520, "proteinas": 24, "carbohidratos": 35, "grasas": 30, "fibra": 1},
            "tiempo_preparacion": "10 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1735,
            "proteinas_totales": 90,
            "carbohidratos_totales": 155,
            "grasas_totales": 80,
            "fibra_total": 11
},
    },
    {
        "dia": 10,
        "desayuno": {
            "nombre": "Yogur griego con Papaya y Manzana + Café",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papaya": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "manzana": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_costeno": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cafe": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Papaya y 50g de Manzana picados.", "Para Melissa: 1 arepa de 100g con 30g de queso costeño.", "Para Jeisson: 1 tajada de pan de 30g con migote (remojar el pan en el Café caliente).", "Preparar 2 tazas de Café (250ml c/u) con 15g de Café y leche caliente."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 19, "carbohidratos": 65, "grasas": 15, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Pasta larga con carne desmechada y pimentón",
            "ingredientes": {
                "pasta_larga": {
                                "cantidad": 120,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "carne_mechar": {
                                "cantidad": 250,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimenton": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pasta_tomate": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 15,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "oregano": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Cocer la pasta en agua con sal según instrucciones. Escurrir.", "Sofreír cebolla y ajo en aceite. Agregar pimentón en tiras.", "Añadir la carne desmechada y la pasta de tomate. Cocer 5 min.", "Mezclar con la pasta cocida. Agregar orégano.", "Servir caliente."],
            "informacion_nutricional": {"calorias": 660, "proteinas": 44, "carbohidratos": 63, "grasas": 20, "fibra": 4},
            "tiempo_preparacion": "30 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Salchichas a la plancha con arepa",
            "ingredientes": {
                "salchichas": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mantequilla": {
                                "cantidad": 10,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 5,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Cortar las salchichas en rodajas o dejar enteras.", "Freír las salchichas en un sartén con aceite vegetal.", "Calentar las arepas en un sartén con mantequilla.", "Servir las salchichas con las arepas."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 18, "carbohidratos": 45, "grasas": 26, "fibra": 2},
            "tiempo_preparacion": "10 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1620,
            "proteinas_totales": 81,
            "carbohidratos_totales": 173,
            "grasas_totales": 61,
            "fibra_total": 10
},
    },
    {
        "dia": 11,
        "desayuno": {
            "nombre": "Yogur griego con Papaya y Uva + Chocolate",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papaya": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "uva": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_doble_crema": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "chocolate_pastilla": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Papaya y 50g de Uva picados.", "Para Melissa: 1 arepa de 100g con 30g de queso mozzarella.", "Para Jeisson: 1 tajada de pan de 30g con 20g de queso doble crema.", "Preparar 2 tazas de Chocolate (250ml c/u) con 15g de Chocolate y leche caliente."],
            "informacion_nutricional": {"calorias": 490, "proteinas": 20, "carbohidratos": 65, "grasas": 17, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Costilla BBQ + papas a la francesa + coleslaw ligera",
            "ingredientes": {
                "costilla_cerdo": {
                                "cantidad": 350,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papa_francesa": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "repollo": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "zanahoria": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mayonesa": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "vinagre_blanco": {
                                "cantidad": 5,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "salsa_bbq": {
                                "cantidad": 40,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 20,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "ajo": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Sazonar las costillas con sal y ajo. Untar con salsa BBQ.", "Asar las costillas en un sartén o parrilla con aceite, 8-10 min por lado.", "Freír las papas a la francesa en aceite caliente hasta dorar. Escurrir.", "Preparar coleslaw: mezclar repollo y zanahoria rallados con mayonesa, vinagre y sal.", "Servir las costillas con las papas y la coleslaw."],
            "informacion_nutricional": {"calorias": 780, "proteinas": 42, "carbohidratos": 50, "grasas": 45, "fibra": 4},
            "tiempo_preparacion": "35 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Sándwich de queso, tomate y aguacate",
            "ingredientes": {
                "pan_tajado": {
                                "cantidad": 120,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 60,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 60,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aguacate": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_oliva": {
                                "cantidad": 5,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Tostar ligeramente el pan tajado.", "Cortar el queso, tomate y aguacate en rodajas.", "Armar el sándwich: pan, queso, tomate, aguacate, sal, pimienta y un hilo de aceite de oliva.", "Servir inmediatamente."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 22, "carbohidratos": 38, "grasas": 28, "fibra": 5},
            "tiempo_preparacion": "10 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1750,
            "proteinas_totales": 84,
            "carbohidratos_totales": 153,
            "grasas_totales": 90,
            "fibra_total": 13
},
    },
    {
        "dia": 12,
        "desayuno": {
            "nombre": "Yogur griego con Papaya y Mango + Milo",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papaya": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mango": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "huevo": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla_larga": {
                                "cantidad": 10,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 5,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_campesino": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "milo": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Papaya y 50g de Mango picados.", "Para Melissa: 1 arepa de 100g con huevo perico (huevo revuelto con tomate, cebolla larga y sal).", "Para Jeisson: 1 tajada de pan de 30g con 20g de queso campesino.", "Preparar 2 tazas de Milo (250ml c/u) con 15g de Milo y leche caliente."],
            "informacion_nutricional": {"calorias": 500, "proteinas": 21, "carbohidratos": 65, "grasas": 18, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Arroz chaufa de pollo",
            "ingredientes": {
                "arroz": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pechuga_pollo": {
                                "cantidad": 250,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "zanahoria": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimenton": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "salsa_soya": {
                                "cantidad": 15,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "agua": {
                                "cantidad": 200,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "aceite_vegetal": {
                                "cantidad": 15,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "cebolla_larga": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "jengibre": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "huevo": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Cocer el arroz y dejar enfriar (o usar arroz del día anterior).", "Cortar la pechuga en cubos pequeños. Sazonar con sal.", "Batir el huevo y hacer una tortilla delgada. Cortar en tiras.", "En un wok o sartén grande, saltear cebolla larga, ajo y jengibre en aceite.", "Agregar el pollo y saltear hasta dorar. Añadir zanahoria y pimentón en cubos.", "Agregar el arroz, salsa de soya y las tiras de huevo. Saltear todo junto 3-4 min.", "Servir caliente."],
            "informacion_nutricional": {"calorias": 650, "proteinas": 45, "carbohidratos": 65, "grasas": 18, "fibra": 3},
            "tiempo_preparacion": "30 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Empanadas de pollo",
            "ingredientes": {
                "masa_empanadas": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pollo_desmechado": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 50,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "color": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Preparar el guiso: sofreír cebolla y tomate picados con sal y color.", "Agregar el pollo desmechado y mezclar bien.", "Rellenar los discos de masa con el guiso de pollo. Cerrar y sellar los bordes.", "Freír las empanadas en aceite caliente hasta dorar por ambos lados.", "Escurrir en papel absorbente y servir."],
            "informacion_nutricional": {"calorias": 520, "proteinas": 24, "carbohidratos": 40, "grasas": 28, "fibra": 2},
            "tiempo_preparacion": "25 min",
            "dificultad": "Media",
        },
        "resumen_nutricional": {
            "calorias_totales": 1670,
            "proteinas_totales": 90,
            "carbohidratos_totales": 170,
            "grasas_totales": 64,
            "fibra_total": 9
},
    },
    {
        "dia": 13,
        "desayuno": {
            "nombre": "Yogur griego con manzana y uva + Waffles con miel + Café",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "manzana": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "uva": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "waffles": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "miel": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cafe": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de manzana y 50g de uva picados.", "Calentar los waffles y servir con miel o sirope.", "Nota: hoy no se usa arepa ni pan (desayuno especial de sábado).", "Preparar 2 tazas de café (250ml c/u) con 15g de café y leche caliente."],
            "informacion_nutricional": {"calorias": 520, "proteinas": 16, "carbohidratos": 75, "grasas": 18, "fibra": 3},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Lasaña de carne + ensalada caprese",
            "ingredientes": {
                "lasagna_pasta": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "carne_molida": {
                                "cantidad": 300,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "tomate": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella_ensalada": {
                                "cantidad": 80,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "albahaca": {
                                "cantidad": 10,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_oliva": {
                                "cantidad": 15,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "vinagre_balsamico": {
                                "cantidad": 10,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "pasta_tomate": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "oregano": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Precalentar horno a 180°C.", "Sofreír cebolla y ajo. Agregar carne molida y dorar.", "Añadir puré de tomate, orégano y sal. Cocer 10 min.", "En una fuente, alternar capas de pasta pre-cocida, salsa de carne y queso mozzarella.", "Hornear 25-30 min hasta que el queso se derrita y gratine.", "Preparar ensalada caprese: rodajas de tomate y mozzarella con albahaca, aceite de oliva y balsámico.", "Servir la lasaña con la ensalada caprese."],
            "informacion_nutricional": {"calorias": 850, "proteinas": 52, "carbohidratos": 55, "grasas": 42, "fibra": 5},
            "tiempo_preparacion": "45 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Wrap de carne desmechada con pimentón",
            "ingredientes": {
                "tortilla_grande": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "carne_mechar": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimenton": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 10,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "ajo": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "comino": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Calentar la carne desmechada en un sartén con aceite, ajo, comino y sal.", "Saltear el pimentón y la cebolla en tiras.", "Calentar las tortillas en un sartén seco.", "Armar los wraps: tortilla, carne, pimentón y cebolla salteados.", "Enrollar y servir."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 32, "carbohidratos": 35, "grasas": 22, "fibra": 3},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1850,
            "proteinas_totales": 100,
            "carbohidratos_totales": 165,
            "grasas_totales": 82,
            "fibra_total": 11
},
    },
    {
        "dia": 14,
        "desayuno": {
            "nombre": "Yogur griego con Manzana y Mango + Chocolate",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "manzana": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mango": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_costeno": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "chocolate_pastilla": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Manzana y 50g de Mango picados.", "Para Melissa: 1 arepa de 100g con 30g de queso costeño.", "Para Jeisson: 1 tajada de pan de 30g con migote (remojar el pan en el Chocolate caliente).", "Preparar 2 tazas de Chocolate (250ml c/u) con 15g de Chocolate y leche caliente."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 19, "carbohidratos": 65, "grasas": 15, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Alitas BBQ + papas a la francesa + bastones de apio o zanahoria",
            "ingredientes": {
                "alitas_pollo": {
                                "cantidad": 450,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "papa_francesa": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "zanahoria": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "apio": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "salsa_bbq": {
                                "cantidad": 40,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "paprika": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo_polvo": {
                                "cantidad": 3,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 20,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Sazonar las alitas con sal, paprika y ajo en polvo.", "Freír u hornear las alitas en aceite hasta que estén doradas y cocidas.", "Bañar las alitas con salsa BBQ y cocer 5 min más.", "Freír las papas a la francesa en aceite caliente hasta dorar. Escurrir.", "Cortar zanahoria y apio en bastones.", "Servir las alitas BBQ con las papas y los bastones vegetales."],
            "informacion_nutricional": {"calorias": 780, "proteinas": 48, "carbohidratos": 40, "grasas": 45, "fibra": 4},
            "tiempo_preparacion": "35 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Burrito de pollo con queso",
            "ingredientes": {
                "tortilla_grande": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pollo_desmechado": {
                                "cantidad": 200,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 40,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 10,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "cebolla": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "sal": {
                                "cantidad": 2,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Calentar el pollo desmechado en un sartén con aceite, cebolla, sal y pimienta.", "Calentar las tortillas en un sartén seco.", "Armar los burritos: tortilla, pollo y queso mozzarella rallado.", "Enrollar y servir caliente."],
            "informacion_nutricional": {"calorias": 480, "proteinas": 34, "carbohidratos": 35, "grasas": 22, "fibra": 2},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1740,
            "proteinas_totales": 101,
            "carbohidratos_totales": 140,
            "grasas_totales": 82,
            "fibra_total": 10
},
    },
    {
        "dia": 15,
        "desayuno": {
            "nombre": "Yogur griego con Uva y Mango + Milo",
            "ingredientes": {
                "yogurt_griego": {
                                "cantidad": 66,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "uva": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "mango": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "arepa": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_campesino": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pan_tajado": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 20,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "milo": {
                                "cantidad": 15,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "leche": {
                                "cantidad": 500,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Servir 33g de yogur griego para cada persona en un bowl.", "Agregar 50g de Uva y 50g de Mango picados.", "Para Melissa: 1 arepa de 100g con 30g de queso campesino.", "Para Jeisson: 1 tajada de pan de 30g con 20g de queso mozzarella.", "Preparar 2 tazas de Milo (250ml c/u) con 15g de Milo y leche caliente."],
            "informacion_nutricional": {"calorias": 490, "proteinas": 20, "carbohidratos": 65, "grasas": 16, "fibra": 4},
            "tiempo_preparacion": "15 min",
            "dificultad": "Facil",
        },
        "almuerzo": {
            "nombre": "Pasta corta con carne de cerdo y calabacín",
            "ingredientes": {
                "pasta_corta": {
                                "cantidad": 120,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "carne_cerdo": {
                                "cantidad": 250,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "calabacin": {
                                "cantidad": 100,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "crema_leche": {
                                "cantidad": 50,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "ajo": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "cebolla": {
                                "cantidad": 30,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 15,
                                "unidad": "ml",
                                "tipo": "volumen"
                },
                "sal": {
                                "cantidad": 4,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "pimienta": {
                                "cantidad": 1,
                                "unidad": "g",
                                "tipo": "peso"
                }
},
            "preparacion": ["Cocer la pasta en agua con sal según instrucciones. Escurrir.", "Cortar la carne de cerdo en cubos pequeños. Sazonar con sal y pimienta.", "Sofreír cebolla y ajo en aceite. Agregar la carne y dorar.", "Añadir el calabacín en cubos y saltear 3-4 min.", "Agregar la crema de leche y cocer 2 min. Mezclar con la pasta.", "Servir caliente."],
            "informacion_nutricional": {"calorias": 680, "proteinas": 42, "carbohidratos": 55, "grasas": 28, "fibra": 4},
            "tiempo_preparacion": "30 min",
            "dificultad": "Media",
        },
        "cena": {
            "nombre": "Empanadas de queso",
            "ingredientes": {
                "masa_empanadas": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "queso_mozzarella": {
                                "cantidad": 150,
                                "unidad": "g",
                                "tipo": "peso"
                },
                "aceite_vegetal": {
                                "cantidad": 50,
                                "unidad": "ml",
                                "tipo": "volumen"
                }
},
            "preparacion": ["Las empanadas de queso son compradas ya listas para asar.", "Calentar el horno o freidora de aire según las instrucciones del paquete.", "Colocar las empanadas en la bandeja.", "Cocinar hasta que estén doradas y el queso derretido.", "Servir calientes."],
            "informacion_nutricional": {"calorias": 560, "proteinas": 22, "carbohidratos": 35, "grasas": 36, "fibra": 1},
            "tiempo_preparacion": "20 min",
            "dificultad": "Facil",
        },
        "resumen_nutricional": {
            "calorias_totales": 1730,
            "proteinas_totales": 84,
            "carbohidratos_totales": 155,
            "grasas_totales": 80,
            "fibra_total": 9
},
    },
]