
Equipos_Argentinos = [
    'Independiente ',
    'Boca Juniors ',
    'River Plate ',
    'Atlético Tucumán ',
    'Estudiantes (LP) ',
    'Racing Club ',
    'Banfield ',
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

cantidad_total_de_equipos = sum(len(n)for n in Todos_los_equipos)
#print(cantidad_total_de_equipos)

import random

Todos_los_equipos_Juntos = []
for equipos in Todos_los_equipos:
    Todos_los_equipos_Juntos.extend(equipos)

Equipos_participantes = random.sample(Todos_los_equipos_Juntos, 32)

print(Equipos_participantes)