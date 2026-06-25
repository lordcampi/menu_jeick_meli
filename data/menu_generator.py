from data.menu_fijo import MENU_FIJO, DIAS_PLAN


class MenuGenerator:
    def __init__(self, dias=DIAS_PLAN, personas=2):
        self.dias = dias
        self.personas = personas
        self.menu = []

    def cargar_menu_fijo(self):
        self.menu = MENU_FIJO[:self.dias]
        return self.menu

    def get_todas_las_recetas(self):
        recetas_usadas = []
        vistos = set()
        for dia in self.menu:
            for comida in ["desayuno", "almuerzo", "cena"]:
                receta = dia[comida]
                nombre = receta["nombre"]
                if nombre not in vistos:
                    vistos.add(nombre)
                    receta_con_categoria = dict(receta)
                    receta_con_categoria["categoria"] = comida
                    recetas_usadas.append(receta_con_categoria)
        return recetas_usadas


