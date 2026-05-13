from equipo import Equipo
from jugador import Jugador


def cargar_datos_iniciales():
    datos = {
        "lakers": [
            "lebron james", "luka doncic", "austin reaves", "rui hachimura",
            "jarred vanderbilt", "gabe vincent", "jaxson hayes", "max christie",
            "dorian finney smith", "cam reddish", "dalton knecht", "shake milton"
        ],
        "warriors": [
            "stephen curry", "draymond green", "jimmy butler", "buddy hield",
            "brandin podziemski", "jonathan kuminga", "trayce jackson davis", "kevon looney",
            "moses moody", "gary payton", "pat spencer", "gui santos"
        ],
        "celtics": [
            "jayson tatum", "jaylen brown", "jrue holiday", "derrick white",
            "kristaps porzingis", "al horford", "payton pritchard", "sam hauser",
            "lukas kornet", "oshae brissett", "xavier tillman", "neemias queta"
        ],
        "bulls": [
            "coby white", "josh giddey", "nikola vucevic", "ayo dosunmu",
            "patrick williams", "lonzo ball", "julian phillips", "jevon carter",
            "talen horton tucker", "dalen terry", "adama sanogo", "torrey craig"
        ],
        "heat": [
            "jimmy butler", "bam adebayo", "tyler herro", "terry rozier",
            "duncan robinson", "jaime jaquez", "nikola jovic", "kevin love",
            "haywood highsmith", "caleb martin", "josh richardson", "thomas bryant"
        ],
        "nets": [
            "cam thomas", "mikal bridges", "ben simmons", "nic claxton",
            "cameron johnson", "dennis schroder", "dorian finney smith", "dayron sharpe",
            "lonnie walker", "trendon watford", "noah clowney", "keon johnson"
        ],
        "bucks": [
            "giannis antetokounmpo", "damian lillard", "khris middleton", "brook lopez",
            "bobby portis", "malik beasley", "pat connaughton", "marjon beauchamp",
            "aj green", "andre jackson", "jae crowder", "thanasis antetokounmpo"
        ],
        "suns": [
            "kevin durant", "devin booker", "bradley beal", "jusuf nurkic",
            "grayson allen", "eric gordon", "royce oneale", "josh okogie",
            "bol bol", "drew eubanks", "nassir little", "damion lee"
        ],
        "mavericks": [
            "kyrie irving", "klay thompson", "pj washington", "dereck lively",
            "daniel gafford", "maxi kleber", "quentin grimes", "naji marshall",
            "spencer dinwiddie", "jaden hardy", "olivier maxence prosper", "dwight powell"
        ],
        "raptors": [
            "scottie barnes", "immanuel quickley", "rj barrett", "jakob poeltl",
            "gradey dick", "ochai agbaji", "bruce brown", "kelly olynyk",
            "gary trent", "davion mitchell", "jamal shead", "jonathan mogbo"
        ]
    }

    for nombre_equipo, lista_jugadores in datos.items():
        equipo = Equipo(nombre_equipo)
        Equipo.lista.append(equipo)
        numero = 1
        for nombre_jugador in lista_jugadores:
            jugador = Jugador(
                nombre=nombre_jugador,
                nacionalidad="usa",
                edad=25,
                salario=1000,
                posicion="base" if numero <= 3 else "alero",
                numero_camiseta=numero,
                estatura=1.90,
                equipo=equipo
            )
            Jugador.lista.append(jugador)
            equipo.jugadores.append(jugador)
            numero += 1
