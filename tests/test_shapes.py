"""Pruebas de las formas SHACL de datos de AR-LEKO-IUS.

El grafo de datos incluye la ontología para que skos:inScheme y las
subclases estén visibles. pySHACL se ejecuta sin inferencia OWL: cada
instancia se tipea con la clase que exige la forma.
"""
from __future__ import annotations

import unittest
from pathlib import Path

from pyshacl import validate
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
SHAPES_PATH = ROOT / "shapes" / "arleko-ius-shapes.ttl"
ONTO_PATH = ROOT / "ontology" / "arleko-ius-0.5.0.ttl"
VALID_PATH = ROOT / "tests" / "data" / "valido.ttl"

SHAPES = Graph().parse(SHAPES_PATH, format="turtle")
ONTOLOGY = Graph().parse(ONTO_PATH, format="turtle")


def run(turtle: str | None = None, *, include_ontology: bool = True):
    data = Graph()
    if include_ontology:
        data += ONTOLOGY
    if turtle:
        data.parse(data=turtle, format="turtle")
    elif not include_ontology:
        raise ValueError("no hay grafo de datos")
    conforms, report_graph, report_text = validate(
        data,
        shacl_graph=SHAPES,
        inference="none",
        abort_on_first=False,
        allow_warnings=True,
    )
    return conforms, report_graph, report_text


def load(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ShapesTests(unittest.TestCase):
    def assertViolation(self, turtle: str, message: str):
        conforms, _, text = run(turtle)
        self.assertFalse(conforms, text)
        self.assertIn(message, text)

    def assertConforms(self, turtle: str | None = None, *, include_ontology: bool = True):
        conforms, _, text = run(turtle, include_ontology=include_ontology)
        self.assertTrue(conforms, text)

    def test_ontologia_sin_instancias_conforme(self):
        self.assertConforms()

    def test_ejemplo_valido_conforme(self):
        self.assertConforms(load(VALID_PATH))

    def test_causa_sin_naturaleza(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:exp a ius:CaseFile .
            ex:causa a ius:Case ; ius:hasFile ex:exp .
            """,
            "hasNature es obligatoria",
        )

    def test_expediente_sin_causa(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:organo a ius:ResolvingBody .
            ex:exp a ius:CaseFile ; ius:handledBy ex:organo .
            """,
            "inCase es obligatorio",
        )

    def test_expediente_sin_organo(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix iusv: <https://w3id.org/arleko/ius/vocab#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:causa a ius:Case ; ius:hasNature iusv:nature_CivilLitigation .
            ex:exp a ius:CaseFile ; ius:inCase ex:causa .
            """,
            "handledBy es obligatorio",
        )

    def test_resolucion_sin_fecha(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:organo a ius:ResolvingBody .
            ex:exp a ius:CaseFile .
            ex:res a ius:Decision ; ius:inFile ex:exp ; ius:issuedBy ex:organo .
            """,
            "decisionDate es obligatoria",
        )

    def test_resolucion_dos_fechas(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:organo a ius:ResolvingBody .
            ex:exp a ius:CaseFile .
            ex:res a ius:Decision ;
                ius:inFile ex:exp ;
                ius:issuedBy ex:organo ;
                ius:decisionDate "2024-01-01"^^xsd:date , "2024-02-01"^^xsd:date .
            """,
            "decisionDate es obligatoria, única",
        )

    def test_identificador_sin_valor(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix iusv: <https://w3id.org/arleko/ius/vocab#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:id a ius:Identifier ; ius:identifierScheme iusv:scheme_CUIJ .
            """,
            "identifierValue es obligatorio",
        )

    def test_hasfile_contradice_incase(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix iusv: <https://w3id.org/arleko/ius/vocab#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:otra a ius:Case ; ius:hasNature iusv:nature_Mediation ; ius:hasFile ex:otroExp .
            ex:otroExp a ius:CaseFile ; ius:inCase ex:otra ; ius:handledBy ex:organo .
            ex:organo a ius:ResolvingBody .
            ex:exp a ius:CaseFile ; ius:inCase ex:otra ; ius:handledBy ex:organo .
            ex:causa a ius:Case ;
                ius:hasNature iusv:nature_CivilLitigation ;
                ius:hasFile ex:exp .
            """,
            "hasFile e inCase no pueden contradecirse",
        )

    def test_orden_federal_con_nivel_provincial(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix iusv: <https://w3id.org/arleko/ius/vocab#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:organo a ius:ResolvingBody ;
                ius:belongsToOrder iusv:order_Federal ;
                ius:governmentLevel iusv:level_Provincial .
            """,
            "el orden no coincide con el nivel de gobierno",
        )

    def test_funcion_judicial_con_poder_ejecutivo(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix iusv: <https://w3id.org/arleko/ius/vocab#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:organo a ius:ResolvingBody ;
                ius:adjudicativeFunction iusv:function_Judicial ;
                ius:belongsToBranch iusv:branch_Executive .
            """,
            "la función adjudicativa y el poder no pueden contradecirse",
        )

    def test_modulos_conformes(self):
        pares = (
            ("ar-b/pba.ttl", "ar-b/pba-shapes.ttl"),
            ("ar-c/caba.ttl", "ar-c/caba-shapes.ttl"),
            ("ar-x/cordoba.ttl", "ar-x/cordoba-shapes.ttl"),
            ("supranacional/supranacional.ttl", "supranacional/supranacional-shapes.ttl"),
        )
        for datos, formas in pares:
            data = Graph()
            data += ONTOLOGY
            data.parse(ROOT / "modules" / datos, format="turtle")
            shapes = Graph().parse(ROOT / "modules" / formas, format="turtle")
            shapes += SHAPES
            conforms, _, text = validate(
                data,
                shacl_graph=shapes,
                inference="none",
                abort_on_first=False,
                allow_warnings=True,
            )
            self.assertTrue(conforms, f"{datos}\n{text}")

    def test_fuero_local_sin_mapeo(self):
        data = Graph()
        data += ONTOLOGY
        data.parse(ROOT / "modules" / "ar-b" / "pba.ttl", format="turtle")
        data.parse(
            data="""
            @prefix pba: <https://w3id.org/arleko/ius/module/ar-b#> .
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix skos: <http://www.w3.org/2004/02/skos/core#> .
            pba:fuero_SinMapa a ius:Fuero , skos:Concept ;
                skos:inScheme pba:FueroScheme ;
                skos:prefLabel "Sin mapeo"@es .
            """,
            format="turtle",
        )
        shapes = Graph().parse(ROOT / "modules" / "ar-b" / "pba-shapes.ttl", format="turtle")
        conforms, _, text = validate(
            data,
            shacl_graph=shapes,
            inference="none",
            abort_on_first=False,
            allow_warnings=True,
        )
        self.assertFalse(conforms, text)
        self.assertIn("falta skos:broadMatch", text)

    def test_resolucion_sin_organo(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:exp a ius:CaseFile .
            ex:res a ius:Decision ;
                ius:inFile ex:exp ;
                ius:decisionDate "2024-01-01"^^xsd:date .
            """,
            "issuedBy es obligatorio",
        )

    def test_identificador_sin_esquema(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:id a ius:Identifier ; ius:identifierValue "CSJ 1/2024" .
            """,
            "identifierScheme es obligatorio",
        )

    def test_cita_sin_funcion(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:cita a ius:LegalBasisCitation .
            """,
            "citationFunction es obligatoria",
        )

    def test_texto_sin_acto(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:texto a ius:DecisionText ; ius:fullText "Texto suelto." .
            """,
            "isTextOf es obligatorio",
        )

    def test_moneda_no_iso(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:pretension a ius:Claim ; ius:claimCurrency "pesos" .
            """,
            "claimCurrency debe ser un código ISO 4217",
        )

    def test_anio_con_tipo_incorrecto(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix iusv: <https://w3id.org/arleko/ius/vocab#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:organo a ius:ResolvingBody .
            ex:causa a ius:Case ;
                ius:hasNature iusv:nature_CriminalProsecution ;
                ius:hasFile ex:exp .
            ex:exp a ius:CaseFile ;
                ius:inCase ex:causa ;
                ius:handledBy ex:organo ;
                ius:caseYear "2024" .
            """,
            "caseYear admite un solo valor",
        )

    def test_acordada_sin_expediente(self):
        self.assertConforms(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:corte a ius:SupremeCourt , ius:ResolvingBody .
            ex:acordada a ius:CourtAdministrativeRule , ius:Decision ;
                ius:issuedBy ex:corte ;
                ius:decisionDate "2024-01-15"^^xsd:date .
            """
        )

    def test_secretaria_no_dicta(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:sec a ius:CourtRegistry .
            ex:exp a ius:CaseFile .
            ex:res a ius:Decision ;
                ius:inFile ex:exp ;
                ius:issuedBy ex:sec ;
                ius:decisionDate "2024-01-15"^^xsd:date .
            """,
            "la secretaría no es el órgano que la dicta",
        )

    def test_provincia_como_localidad(self):
        self.assertViolation(
            """
            @prefix ius: <https://w3id.org/arleko/ius#> .
            @prefix ex: <https://example.org/arleko-ius-test#> .
            ex:loc a ius:Locality ; ius:inProvince ex:otra .
            ex:otra a ius:Locality .
            """,
            "inProvince debe ser una Province",
        )
