
Equipos_Argentinos = [
    'Independiente',
    'Boca Juniors',
    'River Plate',
    'Atlético Tucumán',
    'Estudiantes (LP)',
    'Racing Club',
    'Banfield',
]

Equipos_Bolivianos = [
    'The Strongest',
    'Bolívar',
    'Jorge Wilstermann',
    'Oriente Petrolero',
]

Equipos_Brasileros = [
    'Grêmio',
    'Corinthians',
    'Cruzeiro',
    'Palmeiras',
    'Santos',
    'Flamengo',
    'Vasco da Gama',
    'Chapecoense',
]

Equipos_Chilenos = [
    'Universidad de Chile',
    'Colo-Colo',
    'Santiago Wanderers',
    'Universidad de Concepción',
]

Equipos_Colombianos = [
    'Atlético Nacional',
    'Millonarios',
    'Santa Fe',
    'Junior',
]

Equipos_Ecuatorianos = [
    'Emelec',
    'Delfín',
    'Independiente del Valle',
    'Macará',
]

Equipos_Paraguayos = [
    'Cerro Porteño',
    'Libertad',
    'Guaraní',
    'Olimpia',
]

Equipos_Peruanos = [
    'Alianza Lima',
    'Real Garcilaso',
    'Melgar',
    'Universitario',
]

Equipos_Uruguayos = [
    'Peñarol',
    'Defensor Sporting',
    'Nacional',
    'Montevideo Wanderers',
]

Equipos_Venezolanos = [
    'Monagas',
    'Deportivo Lara',
    'Carabobo',
    'Deportivo Táchira',
]

Todos_los_equipos = [
    Equipos_Argentinos, Equipos_Brasileros, Equipos_Bolivianos, Equipos_Chilenos, Equipos_Colombianos, Equipos_Ecuatorianos, Equipos_Paraguayos, Equipos_Uruguayos, Equipos_Peruanos, Equipos_Venezolanos

]

# numero de equipos solo muestra la cantidad de equipos totales que hay en total. no es necesario para el desarrollo del codigo
numero_de_equipos = sum(len(n)for n in Todos_los_equipos)
#print(numero_de_equipos)

import random

#esta es una sola lista con todos los equipos 
Todos_los_equipos_Juntos = []
for equipos in Todos_los_equipos:
    Todos_los_equipos_Juntos.extend(equipos)

#Aleatoriamente escoge treinta y dos equipos y los guarda en Equipos_participantes
Equipos_participantes = random.sample(Todos_los_equipos_Juntos, 32)

#print(Equipos_participantes)

grupos = []

vueltas = 0
while vueltas < 8:
    grupo = []
    for i in range(4):
        equipo = Equipos_participantes.pop()
        grupo.append(equipo)
    grupos.append(grupo)
    vueltas += 1

goles = [0,1,2,3,4,5,6]
pesos_local = [25, 33, 23, 12, 4, 2, 1]
pesos_visitantes =[36, 36, 18, 7, 2, 1, 0]

clasificados = []

for numero, grupo in enumerate(grupos, start=1):
    print(f'grupo {numero}',grupo)

    puntos = {}
    for equipo in grupo:
        puntos[equipo] = 0

    for i in range(4):
        for j in range(i + 1, 4):
            goles_locales = random.choices(goles, weights=pesos_local)[0]
            goles_visitantes = random.choices(goles, weights=pesos_visitantes)[0]
            if goles_locales > goles_visitantes:
                puntos[grupo[i]] += 3
            elif goles_visitantes > goles_locales:
                puntos[grupo[j]] += 3
            else:
                puntos[grupo[i]] += 1
                puntos[grupo[j]] += 1
            print(f'{grupo [i]} {goles_locales} vs {goles_visitantes} {grupo [j]}')
    #print(puntos)
    orden = sorted(puntos, key=puntos.get, reverse=True)
    clasificados.extend(orden[:2])   

#print(clasificados)    

octavos = []
for i in range(0, 16, 4):
    octavos.append([clasificados[i], clasificados[i + 3]])
    octavos.append([clasificados[i + 2], clasificados[i + 1]])      

print(octavos)  
cuartos = []

for locales, visitantes in octavos:
    goles_locales = random.choices(goles, weights=pesos_local)[0]
    goles_visitantes = random.choices(goles, weights=pesos_visitantes)[0]

   #aca abajo estan los resultados de los partidos de octavos de final
    if goles_locales > goles_visitantes:
        cuartos.append(locales)
    elif goles_visitantes > goles_locales:
        cuartos.append(visitantes)
    else:
        cuartos.append(random.choice([locales, visitantes]))
    print(f'{locales} {goles_locales} vs {goles_visitantes} {visitantes}')
    #aca arriba estan los resultados de los partidos de octavos de final


partidos_de_cuartos = []
for i in range(0, 8, 2):
    partidos_de_cuartos.append([cuartos[i], cuartos[i+1]])

#print(partidos_de_cuartos)
semifinal = []

for locales, visitantes in partidos_de_cuartos:
    goles_locales = random.choices(goles, weights=pesos_local)[0]
    goles_visitantes = random.choices(goles, weights=pesos_visitantes)[0]

   #aca abajo estan los resultados de los partidos de cuartos de final
    if goles_locales > goles_visitantes:
        semifinal.append(locales)
    elif goles_visitantes > goles_locales:
        semifinal.append(visitantes)
    else:
        semifinal.append(random.choice([locales, visitantes]))
    print(f'{locales} {goles_locales} vs {goles_visitantes} {visitantes}')
    #aca arriba estan los resultados de los partidos de cuartos de final

#print(semifinal)

partidos_de_semi = []
for i in range(0, 4, 2):
    partidos_de_semi.append([semifinal[i], semifinal[i+1]])

print(partidos_de_semi)
final = []

for locales, visitantes in partidos_de_semi:
    goles_locales = random.choices(goles, weights=pesos_local)[0]
    goles_visitantes = random.choices(goles, weights=pesos_visitantes)[0]

   #aca abajo estan los resultados de los partidos de la semifinal
    if goles_locales > goles_visitantes:
        final.append(locales)
    elif goles_visitantes > goles_locales:
        final.append(visitantes)
    else:
        final.append(random.choice([locales, visitantes]))
    print(f'{locales} {goles_locales} vs {goles_visitantes} {visitantes}')
    #aca arriba estan los resultados de los partidos de la semifinal

print(final)

Ganador_de_la_Copa_Libertadores = []

equipo_a, equipo_b = final

ida_a = random.choices(goles, weights=pesos_local)[0]
ida_b = random.choices(goles, weights=pesos_visitantes)[0]
print(f'Ida: {equipo_a} {ida_a} vs {ida_b} {equipo_b}')

vuelta_b = random.choices(goles, weights=pesos_local)[0]
vuelta_a = random.choices(goles, weights=pesos_visitantes)[0]
print(f'Vuelta: {equipo_b} {vuelta_b} vs {vuelta_a} {equipo_a}')

global_a = ida_a + vuelta_a
global_b = ida_b + vuelta_b
print(f'Global: {equipo_a} {global_a} - {global_b} {equipo_b}')

if global_a > global_b:
    campeon = equipo_a
elif global_b > global_a:
    campeon = equipo_b
else:
    campeon = random.choice([equipo_a, equipo_b])
    print('¡Se definió por penales!')

print(f'Campeón: {campeon}')

