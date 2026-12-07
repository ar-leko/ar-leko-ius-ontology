"""Preguntas de competencia sobre cinco causas de fuero distinto.

El grafo de ejemplo usa https://example.org/arleko-ius/id/ .
El patrón de publicación es
https://w3id.org/arleko/ius/id/{recurso}/{ISO-3166-2}/{año}/{clave}
y esta versión no aloja esos individuos.
"""
from __future__ import annotations

import unittest
from pathlib import Path

from pyshacl import validate
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
ONTO = ROOT / "ontology" / "arleko-ius-0.5.0.ttl"
SHAPES = ROOT / "shapes" / "arleko-ius-shapes.ttl"
CASOS = ROOT / "tests" / "data" / "cinco-fueros.ttl"
CADENA = ROOT / "tests" / "data" / "cadena.ttl"


def grafo() -> Graph:
    datos = Graph()
    datos.parse(ONTO, format="turtle")
    datos.parse(CASOS, format="turtle")
    return datos


class CompetencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.datos = grafo()
        cls.formas = Graph().parse(SHAPES, format="turtle")

    def test_cinco_fueros_conformes(self):
        conforms, _, text = validate(
            self.datos,
            shacl_graph=self.formas,
            inference="none",
            abort_on_first=False,
            allow_warnings=True,
        )
        self.assertTrue(conforms, text)

    def test_un_caso_por_fuero(self):
        # ¿Cuántas causas hay en cada fuero de la muestra?
        filas = list(self.datos.query("""
            PREFIX ius: <https://w3id.org/arleko/ius#>
            SELECT ?fuero (COUNT(?causa) AS ?n)
            WHERE {
                ?causa a ius:CourtCase ;
                    ius:hasSubjectMatterJurisdiction ?fuero .
            }
            GROUP BY ?fuero
        """))
        self.assertEqual(len(filas), 5)
        self.assertTrue(all(int(n) == 1 for _, n in filas))

    def test_cita_que_aplica(self):
        # ¿Qué resolución aplica una norma?
        filas = list(self.datos.query("""
            PREFIX ius: <https://w3id.org/arleko/ius#>
            PREFIX iusv: <https://w3id.org/arleko/ius/vocab#>
            SELECT ?decision
            WHERE {
                ?decision ius:hasLegalBasis ?cita .
                ?cita ius:citationFunction iusv:cite_Applies .
            }
        """))
        self.assertEqual(len(filas), 1)

    def test_texto_publico_y_reservado(self):
        # ¿Qué resolución tiene el texto reservado y el de la capa pública?
        filas = list(self.datos.query("""
            PREFIX ius: <https://w3id.org/arleko/ius#>
            SELECT ?decision
            WHERE {
                ?decision ius:hasText ?reservado , ?publico .
                ?reservado ius:isAnonymized false .
                ?publico ius:isAnonymized true .
                FILTER (?reservado != ?publico)
            }
        """))
        self.assertEqual(len(filas), 1)

    def test_capa_publica_sin_taxid(self):
        # ¿La muestra que circula lleva identificación tributaria?
        filas = list(self.datos.query("""
            PREFIX ius: <https://w3id.org/arleko/ius#>
            SELECT ?persona
            WHERE { ?persona ius:taxId ?cuit }
        """))
        self.assertEqual(filas, [])

    def test_ciudad_sin_orden(self):
        # ¿Qué órgano de la Ciudad Autónoma no declara orden?
        filas = list(self.datos.query("""
            PREFIX ius: <https://w3id.org/arleko/ius#>
            PREFIX iusv: <https://w3id.org/arleko/ius/vocab#>
            SELECT ?organo
            WHERE {
                ?organo ius:governmentLevel iusv:level_AutonomousCity .
                FILTER NOT EXISTS { ?organo ius:belongsToOrder ?orden }
            }
        """))
        self.assertEqual(len(filas), 1)

    def test_taxid_en_participacion_anonimizada(self):
        datos = Graph()
        datos.parse(ONTO, format="turtle")
        datos.parse(data="""
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix ex: <https://example.org/arleko-ius/id/> .
            ex:persona ius:taxId "20-00000000-0" .
            ex:part a ius:Participation ;
                ius:participant ex:persona ;
                ius:isAnonymized true ;
                ius:anonymizedLabel "la parte" .
        """, format="turtle")
        conforms, _, text = validate(
            datos,
            shacl_graph=self.formas,
            inference="none",
            abort_on_first=False,
            allow_warnings=True,
        )
        self.assertFalse(conforms, text)
        self.assertIn("no lleva taxId", text)

    def test_cadena_conforme(self):
        datos = Graph()
        datos.parse(ONTO, format="turtle")
        datos.parse(CADENA, format="turtle")
        conforms, _, text = validate(
            datos,
            shacl_graph=self.formas,
            inference="none",
            abort_on_first=False,
            allow_warnings=True,
        )
        self.assertTrue(conforms, text)
        self.cadena = datos

    def test_organo_que_resolvio(self):
        datos = Graph()
        datos.parse(ONTO, format="turtle")
        datos.parse(CADENA, format="turtle")
        filas = list(datos.query("""
            PREFIX ius: <https://w3id.org/arleko/ius#>
            SELECT ?organo
            WHERE { ?decision ius:issuedBy ?organo }
        """))
        self.assertEqual(len(filas), 1)

    def test_texto_anonimizado(self):
        datos = Graph()
        datos.parse(ONTO, format="turtle")
        datos.parse(CADENA, format="turtle")
        filas = list(datos.query("""
            PREFIX ius: <https://w3id.org/arleko/ius#>
            SELECT ?texto
            WHERE { ?texto ius:isAnonymized true }
        """))
        self.assertEqual(len(filas), 1)

    def test_norma_y_version_citadas(self):
        datos = Graph()
        datos.parse(ONTO, format="turtle")
        datos.parse(CADENA, format="turtle")
        filas = list(datos.query("""
            PREFIX ius: <https://w3id.org/arleko/ius#>
            SELECT ?norma ?version
            WHERE {
                ?cita ius:citedNorm ?norma ;
                    ius:citedVersion ?version .
            }
        """))
        self.assertEqual(len(filas), 1)

    def test_participacion_fiscal(self):
        datos = Graph()
        datos.parse(ONTO, format="turtle")
        datos.parse(CADENA, format="turtle")
        filas = list(datos.query("""
            PREFIX ius: <https://w3id.org/arleko/ius#>
            PREFIX iusv: <https://w3id.org/arleko/ius/vocab#>
            SELECT ?part
            WHERE { ?part ius:participantRole iusv:role_PublicProsecutor }
        """))
        self.assertEqual(len(filas), 2)


if __name__ == "__main__":
    unittest.main()
