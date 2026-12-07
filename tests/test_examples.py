"""Suite pública: individuos de ejemplo + formas SHACL."""
from __future__ import annotations

import unittest
from pathlib import Path

from pyshacl import validate
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
SHAPES = Graph().parse(ROOT / "shapes" / "arleko-ius-shapes.ttl", format="turtle")
ONTOLOGY = Graph().parse(ROOT / "ontology" / "arleko-ius-0.5.0.ttl", format="turtle")
EJEMPLOS = ROOT / "tests" / "data" / "ejemplos-publicos.ttl"


class ExamplesTests(unittest.TestCase):
    def test_ejemplos_publicos_conformes(self):
        data = Graph()
        data += ONTOLOGY
        data.parse(EJEMPLOS, format="turtle")
        conforms, _, text = validate(
            data,
            shacl_graph=SHAPES,
            inference="none",
            abort_on_first=False,
            allow_warnings=True,
        )
        self.assertTrue(conforms, text)

    def test_ejemplos_tienen_organo_expediente_y_fallo(self):
        g = Graph().parse(EJEMPLOS, format="turtle")
        q = """
        PREFIX ius: <https://w3id.org/arleko/ius#>
        SELECT (COUNT(DISTINCT ?organo) AS ?organos)
               (COUNT(DISTINCT ?exp) AS ?exps)
               (COUNT(DISTINCT ?fallo) AS ?fallos)
        WHERE {
            ?organo a ius:SingleJudgeCourt .
            ?exp a ius:CaseFile .
            ?fallo a ius:FinalJudgment .
        }
        """
        rows = list(g.query(q))
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertGreaterEqual(int(row.organos), 1)
        self.assertGreaterEqual(int(row.exps), 1)
        self.assertGreaterEqual(int(row.fallos), 1)


if __name__ == "__main__":
    unittest.main()
