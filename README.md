# AR-LEKO-IUS — Ontología de la jurisprudencia argentina

**Ontology of Argentine Case Law.** Ontología OWL 2 de la jurisprudencia argentina: causas, expedientes, resoluciones y los órganos que las dictan. Es un esquema de la web semántica para construir grafos de conocimiento de jurisprudencia. Versión 0.5.0. Licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Idiomas: castellano (`es`), inglés (`en`) y portugués (`pt`).

**English.** OWL 2 ontology of Argentine case law, version 0.5.0. Load the Turtle, describe a prosecution case, a court case, a file and a decision, and validate the graph with SHACL. A short guide is at the end of this file.

**Português.** Ontologia OWL 2 da jurisprudência argentina, versão 0.5.0. Carregue o Turtle, descreva o caso, a causa, os autos e a decisão, e valide o grafo com SHACL. O resumo curto está no final deste arquivo.

Palabras clave: jurisprudencia argentina, causas judiciales, sentencias, ontologia, OWL 2, web semántica, web semântica, grafo de conocimiento, SKOS, SHACL, PROV-O, AR-LEKO.

| Identificador | URL |
| :--- | :--- |
| IRI de la ontología | <https://w3id.org/arleko/ius> |
| IRI de la versión 0.5.0 | <https://w3id.org/arleko/ius/0.5.0> |
| Prefijo `ius:` | `https://w3id.org/arleko/ius#` |
| Prefijo `iusv:` | `https://w3id.org/arleko/ius/vocab#` |
| Prefijo `terr:` | `https://w3id.org/arleko/ius/territory#` |
| Alineaciones | [`alignments/arleko-ius-alignments.ttl`](alignments/arleko-ius-alignments.ttl) |
| Módulo Buenos Aires | [`modules/ar-b/pba.ttl`](modules/ar-b/pba.ttl) |
| Módulo Ciudad Autónoma | [`modules/ar-c/caba.ttl`](modules/ar-c/caba.ttl) |
| Módulo Córdoba | [`modules/ar-x/cordoba.ttl`](modules/ar-x/cordoba.ttl) |
| Módulo supranacional | [`modules/supranacional/supranacional.ttl`](modules/supranacional/supranacional.ttl) |
| Documentación HTML | <https://ar-leko.github.io/ar-leko-ius-ontology/> |
| Turtle vigente | <https://ar-leko.github.io/ar-leko-ius-ontology/ontology/arleko-ius.ttl> |
| JSON-LD vigente | <https://ar-leko.github.io/ar-leko-ius-ontology/ontology/arleko-ius.jsonld> |
| RDF/XML vigente | <https://ar-leko.github.io/ar-leko-ius-ontology/ontology/arleko-ius.rdf> |
| N-Triples vigente | <https://ar-leko.github.io/ar-leko-ius-ontology/ontology/arleko-ius.nt> |
| Turtle 0.5.0 | <https://ar-leko.github.io/ar-leko-ius-ontology/0.5.0/arleko-ius.ttl> |
| Formas SHACL | <https://github.com/ar-leko/ar-leko-ius-ontology/blob/main/shapes/arleko-ius-shapes.ttl> |
| Citación | <https://github.com/ar-leko/ar-leko-ius-ontology/blob/main/CITATION.cff> |
| Repositorio | <https://github.com/ar-leko/ar-leko-ius-ontology> |
| Autoría | <https://github.com/ar-leko> |
| AR-LEKO (normas) | <https://w3id.org/arleko> |
| AR-LEKO-PER (personas) | <https://w3id.org/arleko/per> |
| AR-LEKO-JUR (datos abiertos) | <https://w3id.org/arleko-jur> |
| Resumen para modelos | <https://ar-leko.github.io/ar-leko-ius-ontology/llms.txt> |
| Resumen extendido para modelos | <https://ar-leko.github.io/ar-leko-ius-ontology/llms-full.txt> |
| Mapa del sitio | <https://ar-leko.github.io/ar-leko-ius-ontology/sitemap.xml> |

```turtle
@prefix ius:  <https://w3id.org/arleko/ius#> .
@prefix iusv: <https://w3id.org/arleko/ius/vocab#> .
@prefix terr: <https://w3id.org/arleko/ius/territory#> .
@prefix arleko: <https://w3id.org/arleko#> .
```

Un agente debe pedir `https://w3id.org/arleko/ius` con `Accept: text/turtle`, `application/ld+json`, `application/rdf+xml` o `application/n-triples`. La respuesta es `303 See Other` hacia la serialización. Sin ese encabezado, o con el de un navegador, la respuesta es la documentación HTML. `https://w3id.org/arleko/ius/vocab` entrega el mismo documento: los conceptos controlados están definidos ahí. El resumen corto para modelos de lenguaje está en <https://ar-leko.github.io/ar-leko-ius-ontology/llms.txt> y el extendido, con clases y compatibilidad, en <https://ar-leko.github.io/ar-leko-ius-ontology/llms-full.txt>. `robots.txt` permite el rastreo de buscadores y de modelos. La página HTML que responde con código 200 es la que figura como canónica para los buscadores; el IRI permanente de la ontología sigue siendo `https://w3id.org/arleko/ius`.

Los nombres locales de clases y propiedades están en inglés. Las etiquetas y los comentarios están en castellano, inglés y portugués. El castellano es el idioma principal. `https://w3id.org/arleko/ius/territory` entrega el mismo documento: ahí están las 23 provincias y la Ciudad Autónoma. `https://w3id.org/arleko/ius/alignments` entrega el archivo de alineaciones.

La ontología reutiliza OWL 2, Dublin Core, SKOS, ORG, PROV-O, FOAF y ADMS. Se alinea, sin importarlas, con [AR-LEKO](https://w3id.org/arleko), [AR-LEKO-PER](https://w3id.org/arleko/per) y [AR-LEKO-JUR](https://w3id.org/arleko-jur). El territorio de primer orden es ISO 3166-2:AR y cada provincia enlaza a Wikidata. La moneda es ISO 4217. Las materias se ven con el tesauro SAIJ. Dos propiedades toman clases ELI como rango cuando la norma ya tiene IRI ELI, y el identificador de forma ECLI es una convención local: AR no es un código de país ECLI. `aknElement` nombra un elemento de Akoma Ntoso 3.0 y no serializa la resolución. No hay conformidad con LegalRuleML.

Para citar esta versión:

```
ar-leko. AR-LEKO-IUS 0.5.0. Ontología de la jurisprudencia argentina. https://w3id.org/arleko/ius/0.5.0
```

## Cómo usarlo

1. Cargar el núcleo en Turtle: [`ontology/arleko-ius-0.5.0.ttl`](ontology/arleko-ius-0.5.0.ttl), o pedir `https://w3id.org/arleko/ius` con `Accept: text/turtle`.
2. Describir los datos con los prefijos `ius:`, `iusv:` y `terr:`. El caso del ministerio público es `ius:ProsecutionCase`. La causa judicial es `ius:CourtCase`. El expediente es `ius:CaseFile`. El acto es `ius:Decision` y su texto es `ius:DecisionText`.
3. Enlazar la norma citada con un IRI de [AR-LEKO](https://w3id.org/arleko). La persona, si hace falta la ficha, se alinea con [AR-LEKO-PER](https://w3id.org/arleko/per) cargando [`alignments/arleko-ius-alignments.ttl`](alignments/arleko-ius-alignments.ttl) junto con el núcleo.
4. Si el fuero es de Buenos Aires, de la Ciudad, de Córdoba o de un tribunal supranacional, cargar también el módulo de `modules/` y su archivo de formas.
5. Validar el grafo de datos con `shapes/arleko-ius-shapes.ttl` y pySHACL, sin inferencia OWL. El grafo de datos incluye el núcleo para que las subclases estén visibles.
6. Publicar cada individuo con `https://w3id.org/arleko/ius/id/{recurso}/{ISO-3166-2}/{año}/{clave}`. `recurso` es `case`, `file`, `decision`, `text`, `organ` o `person`. Esta versión no aloja esos individuos. Los ejemplos usan `https://example.org/arleko-ius/id/`.

Un grafo mínimo, con los datos que las formas exigen:

```turtle
@prefix ius:  <https://w3id.org/arleko/ius#> .
@prefix iusv: <https://w3id.org/arleko/ius/vocab#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix ex:   <https://example.org/arleko-ius/id/> .

ex:juzgado a ius:SingleJudgeCourt , ius:ResolvingBody ;
    ius:bodyName "Juzgado de ejemplo" ;
    ius:governmentLevel iusv:level_Provincial ;
    ius:belongsToOrder iusv:order_Provincial ;
    ius:adjudicativeFunction iusv:function_Judicial ;
    ius:belongsToBranch iusv:branch_Judicial .

ex:causa a ius:CourtCase ;
    ius:caseCaption "A. c/ B. s/ daños" ;
    ius:hasNature iusv:nature_CivilLitigation ;
    ius:hasFile ex:exp .

ex:exp a ius:CaseFile ;
    ius:inCase ex:causa ;
    ius:handledBy ex:juzgado .

ex:sentencia a ius:Decision ;
    ius:inFile ex:exp ;
    ius:issuedBy ex:juzgado ;
    ius:decisionDate "2024-06-15"^^xsd:date ;
    ius:hasText ex:texto ;
    ius:hasLegalBasis ex:cita .

ex:texto a ius:DecisionText ;
    ius:isTextOf ex:sentencia ;
    ius:isAnonymized false ;
    ius:fullText "Texto de ejemplo." .

ex:cita a ius:LegalBasisCitation ;
    ius:citingDecision ex:sentencia ;
    ius:citationFunction iusv:cite_Applies ;
    ius:citedNorm <https://example.org/arleko/norma/codigo-civil-y-comercial> ;
    ius:citedVersion <https://example.org/arleko/version/codigo-civil-y-comercial/2024> .
```

La cadena completa, con caso del ministerio público, participación y texto anonimizado, está en [`tests/data/cadena.ttl`](tests/data/cadena.ttl). Cinco fueros de ejemplo están en [`tests/data/cinco-fueros.ttl`](tests/data/cinco-fueros.ttl).

---

## 1. Qué es AR-LEKO-IUS

AR-LEKO-IUS es una ontología OWL 2 de la jurisprudencia argentina. Cubre causas y expedientes de cualquier jurisdicción: nacional, federal, provincial, CABA, justicia municipal de faltas y de paz, contencioso administrativo, mediación, ministerio público, defensoría y fisco, en materia civil, penal, contravencional y constitucional.

Describe el órgano que resuelve, la causa como disputa de conjunto, el expediente de cada órgano e instancia, los identificadores que conviven (expediente, CUIJ, Fallos, SAIJ, ECLI), la resolución y su anatomía (considerandos, sumarios, votos), las partes, las citas a normas y a precedentes, y la publicación.

[AR-LEKO](https://w3id.org/arleko) describe las normas. Esta versión no las redefine y no importa esa ontología. `ius:citedNorm` y `ius:interpretsNorm` apuntan a `arleko:Norma`. `ius:citedProvision` y `ius:chargeBasis` apuntan a `arleko:UnidadNormativa`. `ius:citesELI` y `ius:interpretsProvision` usan los IRI de ELI.

AR-LEKO-IUS es un esquema, no un corpus de sentencias. El texto, la fecha y el efecto de un precedente son datos del grafo. La interpretación jurídica queda a cargo de quien aplica el derecho.

## 2. Modelo conceptual

### 2.1. Clases principales

| Clase | Qué representa |
| :--- | :--- |
| `ius:ResolvingBody` | Órgano que dicta resoluciones: tribunal, fiscalía, defensoría, fisco, mediación o arbitraje. Subclase de `org:Organization`. |
| `ius:Case` | Superclase de caso y causa. No es el expediente de un órgano. |
| `ius:ProsecutionCase` | Investigación del ministerio público, incluida la investigación penal preparatoria. Disjunto de `ius:CourtCase`. `ius:Caso` es el IRI en desuso. |
| `ius:CourtCase` | Proceso judicial. Puede señalar el caso de origen con `originatingProsecutionCase`. `ius:Causa` es el IRI en desuso. |
| `ius:CaseFile` | Expediente de un caso o de una causa en un órgano y una instancia. Suele tener número propio. |
| `ius:Identifier` | Número o código de una causa, un expediente o una resolución. Pueden convivir varios. Subclase de `adms:Identifier`. |
| `ius:Decision` | Acto de resolver. El texto, el idioma, la versión y la anonimización están en `ius:DecisionText`. |
| `ius:ReasoningParagraph` | Considerando de una resolución, con texto y orden. `ius:Considerando` es el IRI en desuso. |
| `ius:Headnote` | Sumario de una resolución. `ius:Sumario` es el IRI en desuso. |
| `ius:Holding` | Doctrina o holding que se extrae de una resolución. |
| `ius:Participation` | Intervención de un agente en la causa, con rol. |
| `ius:LegalBasisCitation` | Cita de una norma o de una disposición como fundamento de una resolución. |
| `ius:TerritorialUnit` | Provincia, ciudad autónoma, departamento, partido, municipio, comuna o localidad. |
| `ius:CourtDependency` | Dependencia interna: secretaría, mesa u oficina. Se enlaza con `dependencyOf`. |

`ius:ProsecutionCase` y `ius:CourtCase` son subclases disjuntas de `ius:Case`. `ius:Caso` y `ius:Causa` siguen como IRI equivalentes y en desuso. `ius:Case` y `ius:CaseFile` son subclases de `prov:Entity`. La persona humana es `ius:NaturalPerson`, la misma de AR-LEKO-PER. El rol no es una clase de persona: vive en `ius:Participation` o en `ius:Appointment`. Esa participación no es la ficha. El órgano que resuelve es subclase de `org:Organization`. La secretaría es dependencia y unidad del sistema de justicia: no es `ius:ResolvingBody`. Quien adjudica en el sistema de justicia es `ius:AdjudicativeBody`.

```mermaid
flowchart LR
  caso[ProsecutionCase] -->|originatingProsecutionCase| causa[CourtCase]
  causa -->|hasFile| exp[CaseFile]
  exp -->|handledBy| organo[ResolvingBody]
  causa -->|hasParticipation| part[Participation]
  exp -->|inFile| acto[Decision]
  acto -->|hasText| texto[DecisionText]
  acto -->|hasLegalBasis| cita[LegalBasisCitation]
  cita -->|citedNorm| norma[arleko:Norma]
  cita -->|citedVersion| version[arleko:Version]
```

Una acordada (`ius:CourtAdministrativeRule`) puede existir sin expediente. El resto de las resoluciones señala el expediente con `inFile`.

### 2.2. Propiedades principales

**Órgano y territorio**
- `belongsToOrder`, `hasSubjectMatterJurisdiction`, `instanceLevel`
- `partOfBody`, `reviewsBody`, `locatedIn`, `judicialDistrict`
- `bodyName`, `localCourtCode`

**Caso, causa y expediente**
- `originatingProsecutionCase` enlaza la causa judicial con el caso del ministerio público
- `hasFile` / `inCase`
- `handledBy`, `atInstance`, `elevatedFrom`
- `hasNature`, `hasProceedingType`, `hasCompetenceBasis`
- `relatedCase`, `accumulatedWith`, `derivesFromCase`

**Resolución**
- `inFile`, `issuedBy`, `decisionDate`, `decisionType`
- `hasText`, `hasReasoningParagraph`, `hasHeadnote`, `hasOpinion`, `hasHolding`
- `cites`, `follows`, `distinguishes`, `overrules`
- `hasLegalBasis`, `citedNorm`, `citedProvision`, `citesELI`, `interpretsNorm`, `interpretsProvision`

**Identificadores**
- `hasIdentifier`, `previousIdentifier`, `identifierScheme`, `identifierValue`

`decisionDate` es funcional: una resolución tiene una sola fecha de decisión.

### 2.3. Vocabularios

Los conceptos SKOS viven en `iusv:` y en el mismo documento que las clases. Cada lista es nacional. Un valor de una provincia o de un fuero se cuelga del concepto nacional con `skos:broader`.

| Esquema | Ejemplos |
| :--- | :--- |
| `iusv:JurisdictionalOrderScheme` | federal, nacional ordinario, provincial, interamericano, Mercosur. No incluye la Ciudad ni el municipio |
| `iusv:FueroScheme` | civil y comercial cuelgan de civil y de comercial; penal económico y penal juvenil cuelgan de penal; contencioso administrativo y tributario cuelga de los dos |
| `iusv:InstanceLevelScheme` | primera, segunda, casación, extraordinaria, originaria, mediación |
| `iusv:CompetenceBasisScheme` | materia federal, territorial, originaria, concurrente |
| `iusv:CaseNatureScheme` | contencioso, penal, contravencional, amparo, mediación, tributario |
| `iusv:ProceedingTypeScheme` | ordinario, amparo, hábeas corpus, instrucción, oral, casación, queja |
| `iusv:IdentifierSchemeScheme` | expediente, CUIJ, Fallos, SAIJ, identificador de forma ECLI, cita neutral |
| `iusv:ParticipantRoleScheme` | demandante, demandado, denunciante, denunciado, imputado, querellante, víctima, tercero, testigo, perito, perito de parte, tutor, curador, abogado, fiscal, defensor oficial, mediador |
| `iusv:DecisionTypeScheme` | sentencia definitiva, interlocutoria, proveído, auto, plenario, acordada, homologación, veredicto, acto administrativo, disposición fiscal, laudo |
| `iusv:OutcomeScheme` | hace lugar, rechaza, condena, absuelve, sobresee, confirma, revoca, anula, casa, homologa, archiva, acuerdo |
| `iusv:DecisionRoleScheme` | presidente, preopinante, vocal, conjuez, subrogante, juez unipersonal |
| `iusv:OpinionTypeScheme` | mayoría, disidencia, disidencia parcial, voto concurrente, adhesión |
| `iusv:CitationFunctionScheme` | aplica, interpreta, antecedente, distingue, se aparta, inconstitucional, constitucional, fundamento de la pretensión o de la defensa |
| `iusv:SubjectMatterScheme` | dos niveles: civil, familia, comercial, laboral, penal, administrativo, tributario, constitucional y las materias que cuelgan de ellos |
| `iusv:SanctionTypeScheme` | prisión, multa, inhabilitación, decomiso, clausura, indemnización, astreintes, reglas de conducta |
| `iusv:OffenseCategoryScheme` | delito, contravención, falta, infracción administrativa, infracción tributaria |
| `iusv:ProtectionCategoryScheme` | menor, violencia sexual, violencia de género, testigo protegido, salud, secreto fiscal, secreto profesional, secreto de sumario |
| `iusv:ConfidentialityLevelScheme` | público, acceso restringido, reservado, secreto, secreto de sumario |
| `iusv:RemedyTypeScheme` | apelación, casación, extraordinario federal y provincial, queja, nulidad, reposición, aclaratoria, inconstitucionalidad, revisión, reconsideración, jerárquico, alzada |
| `iusv:ReviewStandardScheme` | hecho y derecho, cuestión de derecho, constitucionalidad, legalidad, arbitrariedad, cuestión federal, gravedad institucional, absurdo |
| `iusv:BindingEffectScheme` | inter partes, erga omnes, doctrina plenaria, precedente persuasivo, cosa juzgada, efecto colectivo |
| `iusv:HoldingTypeScheme` | ratio decidendi, obiter dictum, doctrina plenaria, doctrina legal, sumario oficial |
| `iusv:IdentifierStatusScheme` | vigente, anterior, acumulado, anulado, provisorio |
| `iusv:CostsAllocationScheme` | a la vencida, por su orden, en el orden causado, eximidas, a cargo del actor o del demandado, sin condena |
| `iusv:ConcurrenceTypeScheme` | concurso ideal, concurso real, delito continuado, concurso aparente |
| `iusv:AppointmentModeScheme` | titular, subrogante, conjuez, interino, suplente, por sorteo |
| `iusv:GovernmentLevelScheme` | supranacional, nacional, provincial, CABA, municipal. Los cuatro últimos tienen `skos:exactMatch` con AR-LEKO. El supranacional no, porque AR-LEKO 1.3.0 no lo define |
| `iusv:AdjudicativeFunctionScheme` | judicial, administrativa, alternativa, ministerio público. Fiscal y defensa cuelgan del ministerio público |
| `iusv:GovernmentBranchScheme` | judicial, ejecutivo, legislativo. El ministerio público no es un poder |
| `iusv:LocalDivisionTypeScheme` | departamento, partido (cuelga del departamento), comuna |

El primer orden territorial está instanciado: `terr:AR-B` es la provincia de Buenos Aires y `terr:AR-C` es la Ciudad Autónoma. El código de primer orden es ISO 3166-2:AR (`ius:isoCode`). El municipio sigue siendo el gobierno local. La división territorial es una sola clase, `LocalDivision`, y el nombre local va en `divisionType`: departamento, partido o comuna. El partido cuelga del departamento. El código de esa unidad va en `geographicCode`: un indicador del nomenclador geográfico del INDEC o, si esa unidad no lo tiene, de otro estándar geográfico argentino. Esta versión no carga el padrón.

Los tres ejes de un órgano no se sustituyen. `governmentLevel` dice el piso: supranacional, nacional, provincial, Ciudad o municipal. `adjudicativeFunction` dice si adjudica como tribunal, como administración, como medio alternativo o como ministerio público. `belongsToOrder` dice el sistema de tribunales: federal, nacional ordinario, provincial, interamericano o del Mercosur. La justicia de la Ciudad y la municipal no tienen orden. Una forma SHACL rechaza el cruce imposible: orden federal con nivel provincial, función judicial con poder ejecutivo, función administrativa con poder judicial, ministerio público con cualquiera de los tres poderes.

`localEcliIdentifier` copia la sintaxis `ECLI:AR:[código de tribunal]:[año]:[id]`. El código de tribunal va en `localCourtCode`. `ecliIdentifier` y `ecliCourtCode` quedan en desuso. ECLI es un esquema de la Unión Europea y AR no es un código de país registrado: el literal es una convención local, no un ECLI.

### 2.4. Núcleo y módulos

El núcleo (`ius:`, `iusv:`) no absorbe el nombre de cada provincia. Un fuero fusionado que ya es nacional, como civil y comercial, queda en el núcleo y cuelga de los fueros atómicos con `skos:broader`. El fuero, el órgano y el trámite que solo usa una jurisdicción van en `modules/`, con `skos:broadMatch` hacia el núcleo, y con sus propias formas.

| Módulo | Qué trae | Mapeo |
| :--- | :--- | :--- |
| [`modules/ar-b/`](modules/ar-b/pba.ttl) | Fueros civil y comercial, contencioso administrativo y familia; juicio de apremio; Suprema Corte de Buenos Aires | `broadMatch` a los fueros y al trámite del núcleo. Nivel provincial y orden provincial |
| [`modules/ar-c/`](modules/ar-c/caba.ttl) | Contencioso administrativo y tributario; penal, contravencional y de faltas; juicio de faltas; Tribunal Superior de la Ciudad | `broadMatch` a los fueros atómicos. Nivel de Ciudad Autónoma, sin orden |
| [`modules/ar-x/`](modules/ar-x/cordoba.ttl) | Civil y comercial, familia, juicio abreviado y Tribunal Superior de Córdoba | `broadMatch` al núcleo. Nivel provincial y orden provincial |
| [`modules/supranacional/`](modules/supranacional/supranacional.ttl) | Corte Interamericana y Tribunal Permanente de Revisión del Mercosur | Nivel supranacional y orden interamericano o del Mercosur. No son una corte suprema argentina y no llevan poder |

Cada módulo declara `owl:imports` del núcleo. El núcleo no importa los módulos. Los IRI son `https://w3id.org/arleko/ius/module/ar-b`, `ar-c`, `ar-x` y `supranacional`. Las formas de cada uno están al lado del Turtle. Una provincia que todavía no tiene módulo se agrega del mismo modo: no se abre una clase nueva en el núcleo.

## 3. Estándares de compatibilidad

`dcterms:conformsTo` nombra solo los vocabularios que la ontología usa. `dcterms:requires` nombra las referencias externas. Esas referencias están declaradas para que el archivo entre en OWL 2 DL, y no se importan: no entran sus axiomas.

| Estándar | Uso en AR-LEKO-IUS |
| :--- | :--- |
| OWL 2 DL | Perfil del archivo. ROBOT `validate-profile --profile DL` lo acepta. HermiT no encuentra contradicción. |
| RDF 1.1 y Turtle | Serialización canónica. También hay JSON-LD, RDF/XML y N-Triples. |
| Dublin Core Terms | Metadatos de la ontología. En los datos, el mismo valor puede repetirse con la propiedad DC de la tabla de abajo. |
| SKOS | 39 esquemas y 326 conceptos, con `prefLabel`, `definition` e `inScheme`. |
| ORG, PROV-O, FOAF, ADMS | El órgano, el expediente, el acto, el agente y el identificador reutilizan esas clases. |
| SHACL | Validación de instancias en `shapes/`. pySHACL se ejecuta sin inferencia OWL. |
| AR-LEKO | Normas, unidades normativas y versiones citadas. |
| AR-LEKO-PER | La persona humana y la persona jurídica, en el archivo de alineaciones. |
| AR-LEKO-JUR | Misma distinción entre caso del ministerio público y causa judicial, como `rdfs:seeAlso`. |
| ISO 3166-2:AR | Provincia y Ciudad Autónoma, en `ius:isoCode`. |
| ISO 4217 | Moneda de una pretensión o de una sanción: tres letras, por ejemplo `ARS`. |
| ISO 639 | Etiquetas en castellano, inglés y portugués. Los comentarios largos pueden estar solo en castellano. |
| ELI | `citesELI` e `interpretsProvision` toman clases ELI como rango cuando la norma ya tiene IRI ELI. |
| ECLI | `localEcliIdentifier` copia la forma `ECLI:AR:[tribunal]:[año]:[id]`. AR no es un código de país ECLI. |
| Akoma Ntoso 3.0 | `aknElement` guarda un nombre de elemento que existe en ese esquema: `judgment`, `doc`, `motivation`, `judgmentSummary`, `opinion`. |
| Wikidata, INDEC, tesauro SAIJ | `rdfs:seeAlso` del territorio y de las materias. |
| URN:LEX, LexML, tablas del CNJ | `rdfs:seeAlso` para el portugués jurídico. |

La ontología, como recurso, lleva `dcterms:title`, `description`, `creator`, `publisher`, `created`, `modified`, `issued`, `license`, `rights`, `language`, `subject`, `identifier`, `hasVersion`, `bibliographicCitation`, `conformsTo`, `relation` y `requires`. El idioma está en Library of Congress (ISO 639-1) y en Lexvo (ISO 639-3).

En los datos, el valor puede repetirse con Dublin Core. No es una subpropiedad: Dublin Core y SKOS declaran propiedades de anotación, y OWL 2 DL no permite que una propiedad de datos o de objeto las especialice.

| Dato | Propiedad | Se puede repetir como |
| :--- | :--- | :--- |
| Carátula | `caseCaption` | `dcterms:title` |
| Fechas de acto, inicio, hechos, resolución, notificación, firmeza y publicación | `eventDate` y las fechas que la especializan | `dcterms:date` |
| Cita legible | `preferredCitation` | `dcterms:bibliographicCitation` |
| Identificador local de forma ECLI, y el valor del identificador | `localEcliIdentifier`, `identifierValue` | `dcterms:identifier` |
| Materia como concepto | `hasSubject` | `dcterms:subject` |
| Idioma como recurso | `expressedIn` | `dcterms:language` |
| Fuente como recurso | `derivedFromSource` | `dcterms:source` |

`localEcliIdentifier` es el nombre vigente. `ecliIdentifier` queda en desuso. `decisionLanguage`, `keyword` y `sourceURL` son atajos literales. `dcterms:requires` nombra AR-LEKO, AR-LEKO-PER, AR-LEKO-JUR y la ontología ELI como referencias externas. No hay `owl:imports`.

La compatibilidad con los otros proyectos está en [`alignments/arleko-ius-alignments.ttl`](alignments/arleko-ius-alignments.ttl). No hay `owl:imports`. Cargar ese archivo activa las subclases.

| Proyecto | Qué se comparte | Qué no se funde |
| :--- | :--- | :--- |
| AR-LEKO | `citedNorm` e `interpretsNorm` apuntan a `arleko:Norma`. `citedProvision` y `chargeBasis` apuntan a `arleko:UnidadNormativa`. `citedVersion` apunta a `arleko:Version`. `TerritorialUnit` es subclase de `arleko:UnidadTerritorial` en las alineaciones. Los niveles de gobierno coinciden con `arlekov:NivelJurisdiccion`. | `Province` no es `arleko:Jurisdiccion`. El territorio y el orden jurídico son dimensiones distintas. `ResolvingBody` no es `arleko:OrganoEmisor`: una acordada puede ser una norma, el tribunal no lo es por el solo hecho de sentenciar. |
| AR-LEKO-PER | En las alineaciones, `NaturalPerson` es subclase de `arper:NaturalPerson` y `LegalEntity` de `arper:LegalPerson`. `ResolvingBody` es subclase de `arper:Organization`. `taxId` remite a `fiscal:hasTaxIdentifier` sin afirmar el identificador. | `Participation` y el cargo no son la ficha. Participar en el expediente no crea otra persona ni asigna el rol. |
| AR-LEKO-JUR | `ProsecutionCase` se ve con `arlekojur:Caso` y `CourtCase` con `arlekojur:Causa`. `originatingProsecutionCase` se ve con `casoOrigen`. Los IRI en desuso conservan el mismo `seeAlso`. `CaseFile` se ve con `Expediente`. | No hay `owl:equivalentClass` ni subclase. La estadística de JUR es anónima. La jurisprudencia puede identificar el expediente. |

## 4. Validación

Las formas SHACL de datos están en `shapes/arleko-ius-shapes.ttl`, aparte de la ontología. Cada módulo trae la suya. Comprueban instancias, no el archivo de la ontología. Ahí van las restricciones de negocio: una resolución sin órgano o sin fecha, un identificador sin esquema, una moneda que no es ISO 4217, un fuero o una materia de la clase equivocada, `aknElement` con nombres Akoma Ntoso 3.0, `geographicCode` con formato INDEC u otro código argentino, el anclaje concepto→scheme, la secretaría que no dicta y la capa pública sin `taxId`. El núcleo añade `owl:Restriction` mínimas en `Decision`, `Identifier` y `CaseFile`; SHACL sigue siendo la validación cerrada de carga. La suite pública está en `tests/data/ejemplos-publicos.ttl` y el CI (`.github/workflows/validate.yml`) corre ROBOT DL, ELK, HermiT y pySHACL en cada commit.

En OWL quedan los axiomas de estructura. La persona humana, la persona jurídica y el ente sin personería son disjuntos, y también lo son el ente público y el privado, la provincia y la Ciudad Autónoma, el caso y el expediente, y el acto y su texto. `partOfBody` es transitiva. `hasFile`/`inCase`, `hasParticipation`/`participationIn`, `hasText`/`isTextOf`, `hasDesignation`/`designationOf` y `hasLegalBasis`/`citingDecision` son inversas. `decisionDate` especializa solo `eventDate`. `derivedFromSource` tiene rango `prov:Entity`. `hasIdentifier` alcanza también al órgano y a la publicación. `claimCurrency` y `sanctionCurrency` son `ius:ISO4217Code`. Las propiedades que servían a varias clases ya no tienen un dominio de unión: esa unión clasificaba al sujeto como miembro anónimo de todas ellas.

El grafo de datos debe incluir `ontology/arleko-ius-0.5.0.ttl`. pySHACL se ejecuta sin inferencia OWL: la instancia se tipea con la clase que exige la forma. Una advertencia no invalida el informe; un incumplimiento sí.

El archivo de la ontología, sin instancias de caso ni de causa, es conforme. También lo es `tests/data/valido.ttl`, un amparo ante la Corte tipado como `CourtCase`, con nivel nacional, orden federal y función judicial. La batería `tests/test_shapes.py` tiene 22 pruebas y terminó sin fallos. Incluye los cuatro módulos. `tests/test_competency.py` agrega las preguntas sobre los cinco fueros y sobre la cadena caso, causa, expediente, resolución, texto y cita.

Para repetirla:

```bash
python3 -m venv .venv
.venv/bin/pip install pyshacl
.venv/bin/python -m unittest tests.test_shapes tests.test_competency
```

El perfil cubre estas comprobaciones:

- `Case`, `ProsecutionCase`, `CourtCase` y los IRI en desuso `Caso` y `Causa`: `hasNature` obligatoria y única; al menos un `hasFile`. Si `hasFile` e `inCase` están afirmados, no pueden contradecirse.
- `CaseFile`: `inCase` y `handledBy` obligatorios y únicos. `caseYear` es `xsd:gYear` y `filingDate` es `xsd:date`.
- `Decision`: `issuedBy` y `decisionDate` obligatorios y únicos. `inFile` es obligatorio, salvo en una acordada (`CourtAdministrativeRule`). `decisionDate` es `xsd:date`. Una resolución no la dicta una secretaría.
- `DecisionText`: `isTextOf` obligatorio y único. `isAnonymized` es booleano y `decisionLanguage` es `xsd:language`.
- `LegalBasisCitation`: `citationFunction` obligatoria. `citedNorm` y `citedVersion`, si están, son IRI.
- `Participation`: `participant` es un `Agent` y `participantRole` es un `ParticipantRole`.
- `Identifier`: `identifierValue` y `identifierScheme` obligatorios y únicos. `hasIdentifier` de la causa, el expediente, la resolución, el órgano y la publicación exige un `Identifier`.
- `Claim` y `Sanction`: la moneda, si está, es un código alfabético ISO 4217 de tres letras.
- `ResolvingBody`: si el orden y el nivel están los dos, tienen que coincidir. Si la función y el poder están los dos, no pueden contradecirse. Un fuero de módulo sin `skos:broadMatch` no pasa la forma de ese módulo.

El Turtle vigente se parseó con RDFLib: 6.185 tripletas, 148 clases, 141 propiedades de objeto, 77 propiedades de datos, 3 propiedades de anotación, 326 conceptos SKOS, 39 esquemas y 24 unidades de primer orden. Cada concepto tiene esquema, etiqueta y definición. ROBOT `validate-profile --profile DL` acepta el archivo, y HermiT no encuentra contradicción. Las clases de vocabulario tienen individuos. Las alineaciones suman 49 tripletas y también parsean. Las 36 pruebas de `tests/test_shapes.py`, `tests/test_competency.py` y `tests/test_examples.py` pasan. El ejemplo válido es una causa judicial, no un caso del ministerio público.

## 5. Límites del modelo

- La materia es una lista nacional de dos niveles, no el catálogo de cada tipo penal. Un valor más fino se cuelga con `skos:broader`.
- El padrón de localidades no está cargado. `geographicCode` guarda el indicador del INDEC o de otro estándar geográfico argentino. Las 23 provincias y la Ciudad Autónoma usan ISO 3166-2.
- El núcleo no instancia juzgados ni fiscalías. Los módulos de Buenos Aires, de la Ciudad, de Córdoba y el supranacional traen el tribunal de cierre de cada uno, no el padrón. El resto de las provincias todavía no tiene módulo.
- `CourtRegistry` es unidad del sistema de justicia y también dependencia. No es `ResolvingBody`: una secretaría no sentencia por ser secretaría.
- Esta versión no decide si un precedente obliga, ni si una norma está vigente. Eso lo anota quien carga el grafo, con `ius:bindingEffect` y con AR-LEKO.
- Los nombres locales están en inglés. Las etiquetas están en castellano.
- El perfil SHACL cubre el núcleo de causa, expediente, resolución, identificador y moneda. Cada módulo añade el suyo. Una fuente puede añadir otro perfil.
- AR-LEKO-JUR no se importa. `ius:ProsecutionCase` y `ius:CourtCase` siguen su distinción y no son sus clases. Un grafo que mezcle estadística y jurisprudencia carga las dos ontologías y las alineaciones.
- La persona es la de AR-LEKO-PER cuando se cargan las alineaciones. El rol de juez, fiscal, abogado, perito o mediador no es la clase de esa persona.

## 6. Vocabularios externos

La lista nacional ya tiene jerarquía donde el derecho la tiene: fuero, materia e infracción usan `skos:broader`. Una lista plana no gana un padre inventado. `skos:definition` está en los esquemas y en los conceptos cuya etiqueta no alcanza: identificadores, protección y capas. Las 24 unidades de primer orden llevan `skos:notation` ISO 3166-2.

Las alineaciones apuntan al recurso que existe:

| Lista | Enlace | Qué no se afirma |
| :--- | :--- | :--- |
| Materias | Tesauro SAIJ, <http://vocabularios.saij.gob.ar/saij/> | Un `skos:exactMatch` por materia. El descriptor se acerca con `skos:closeMatch` en el grafo de datos, cuando ese descriptor tiene IRI. |
| CUIJ | Resolución del Consejo de la Magistratura de la Ciudad 19/2019 | Un estándar federal único. No aparece, en las fuentes consultadas, un IRI nacional que defina una sola clave. El número de cada jurisdicción sigue en el esquema de expediente. |
| Territorio | ISO 3166-2, Wikidata en cada provincia y en la Ciudad, INDEC en `geographicCode` | El padrón de localidades. El código INDEC no reemplaza al ISO de primer orden. |
| Portugués jurídico | URN:LEX (RFC 5122), LexML y las tablas procesuales unificadas del CNJ | Que esas listas sean argentinas. No hay `exactMatch` y el esquema CNJ no volvió como identificador de esta ontología. |

`dcterms:relation` conserva el IRI que publica cada proyecto: <https://w3id.org/arleko>, <https://w3id.org/arleko/per> y <https://w3id.org/arleko-jur>. El guion de `arleko-jur` es el de ese IRI.

## 7. Datos personales

Hay dos capas. La capa pública es la que puede circular entre organismos: etiqueta anonimizada, texto anonimizado, fuero, número y resolución. La capa personal guarda el nombre, la ocupación, la identificación tributaria y la matrícula. La Ley 25.326 define el dato personal y la disociación. La Regla 5 de Heredia pide suprimir, anonimizar o inicializar los datos de menores, familia, salud, sexualidad y violencia. Esta ontología no declara conformidad con esa ley ni con esas reglas: las cita para decir qué dato va en cada capa.

La matrícula es `ius:ProfessionalRegistration`. La emite `ius:ProfessionalCollege` con `issuedByCollege`. `registrationNumber` queda en desuso.

Una participación anonimizada sin etiqueta, o con `taxId` en la persona, no pasa la forma.

## 8. Identificadores, versiones y preguntas de competencia

Los individuos de un grafo no viven en el documento de la ontología. Quien publica los datos acuña:

`https://w3id.org/arleko/ius/id/{recurso}/{ISO-3166-2}/{año}/{clave}`

`recurso` es `case`, `file`, `decision`, `text`, `organ` o `person`. La persona que ya tiene ficha en AR-LEKO-PER usa el IRI de esa ficha. Esta versión 0.5.0 no aloja esos individuos: el redirect de w3id sirve la ontología, los vocabularios, el territorio, las alineaciones y los módulos. El patrón está documentado en [`docs/uris.html`](docs/uris.html) y la forma `shape:IriIndividuoPublico` lo valida con regex. Los cinco casos de prueba usan `https://example.org/arleko-ius/id/` para no acuñar un IRI público de prueba.

La capa relacional cubre firmeza (`becameFinalDate` / `firmnessDate`, `isFinal`), período de participación (`participationStart` / `participationEnd`), pretensión (`hasClaim` / `claimOf`), sanción (`imposesSanction` / `hasSanction` / `sanctionOf`), cita con versión AR-LEKO (`citedVersion`, `citedVersionAt`) y sucesión de órganos (`successorOf` / `predecessorOf`). `CourtRegistry` hereda solo de `CourtDependency`; la unidad del sistema de justicia se afirma con `hasJusticeSystemStanding`. El módulo opcional [`ontology/ius-core-imports.ttl`](ontology/ius-core-imports.ttl) hace `owl:imports` del núcleo y de las hermanas con IRI de versión.

La versión sigue en 0.5.0. El redirect que la publica está en [`publication/w3id/ids/arleko/ius/`](publication/w3id/ids/arleko/ius/). El directorio padre `/arleko/` ya está en w3id y no captura `/ius/`. Un IRI que cambia de nombre queda con `owl:deprecated true` y, si es la misma clase o la misma propiedad, con `owl:equivalentClass` o `owl:equivalentProperty`. No se borra un IRI ya documentado. El registro de esta versión está en el comentario de la ontología.

Para que `https://w3id.org/arleko/ius` resuelva:

1. Publicar este repositorio en `main` y activar GitHub Pages desde la carpeta `docs/`.
2. Crear la etiqueta git `0.5.0` sobre ese commit. El IRI de versión pide los archivos a jsDelivr con `@0.5.0`. El IRI sin versión sigue `main`.
3. Copiar `publication/w3id/ids/arleko/ius/` a `ids/arleko/ius/` en un fork de <https://github.com/perma-id/w3id.org>.
4. Abrir el pull request. El contacto del directorio es `ar-leko`.

Hasta que ese pull request se fusione y la etiqueta exista, el IRI permanente todavía no responde.

Las preguntas de competencia están en `tests/test_competency.py` y corren sobre `tests/data/cinco-fueros.ttl`: civil, penal federal, laboral, contencioso de la Ciudad y familia. Preguntan cuántas causas hay por fuero, qué resolución aplica una norma, qué resolución tiene texto reservado y texto público, si la muestra lleva identificación tributaria y qué órgano de la Ciudad no declara orden.

---

## English summary

**AR-LEKO-IUS 0.5.0** is an OWL 2 ontology of Argentine case law. Request `https://w3id.org/arleko/ius` with `Accept: text/turtle`. The prefix `ius:` is `https://w3id.org/arleko/ius#`.

A graph uses `ProsecutionCase` for a public-prosecution investigation and `CourtCase` for a judicial proceeding. `CaseFile` is the docket of one body. `Decision` is the act and `DecisionText` is its wording. A court registry is a justice-system unit and is not the body that decides. Cite a statute with `citedNorm` and `citedVersion`, pointing at [AR-LEKO](https://w3id.org/arleko). Load [`alignments/arleko-ius-alignments.ttl`](alignments/arleko-ius-alignments.ttl) when the person should also be an [AR-LEKO-PER](https://w3id.org/arleko/per) person. Validate instance data with `shapes/arleko-ius-shapes.ttl` and pySHACL, with OWL inference off.

The file conforms to OWL 2 DL, Dublin Core, SKOS, ORG, PROV-O, FOAF and ADMS. Provinces use ISO 3166-2:AR. Money uses an ISO 4217 alphabetic code. Two properties take ELI classes as their range. `localEcliIdentifier` copies ECLI syntax; AR is not a registered ECLI country code. `aknElement` names an Akoma Ntoso 3.0 element and does not serialize the decision. [AR-LEKO-JUR](https://w3id.org/arleko-jur) shares the prosecution-case / court-case distinction as a `seeAlso` link.

Cite this version: ar-leko. AR-LEKO-IUS 0.5.0. Ontology of Argentine Case Law. https://w3id.org/arleko/ius/0.5.0

## Resumo em português

A **AR-LEKO-IUS 0.5.0** é uma ontologia OWL 2 da jurisprudência argentina. Peça `https://w3id.org/arleko/ius` com `Accept: text/turtle`. O prefixo `ius:` é `https://w3id.org/arleko/ius#`.

O grafo usa `ProsecutionCase` para a investigação do Ministério Público e `CourtCase` para o processo judicial. `CaseFile` são os autos de um órgão. `Decision` é o ato e `DecisionText` é o seu texto. A secretaria é uma unidade do sistema de justiça e não é o órgão que decide. A norma citada liga-se à [AR-LEKO](https://w3id.org/arleko) com `citedNorm` e `citedVersion`. O arquivo de alinhamentos faz da pessoa uma pessoa de [AR-LEKO-PER](https://w3id.org/arleko/per). Os dados validam-se com `shapes/arleko-ius-shapes.ttl` e pySHACL, sem inferência OWL.

O arquivo está conforme a OWL 2 DL, Dublin Core, SKOS, ORG, PROV-O, FOAF e ADMS. As províncias usam ISO 3166-2:AR. A moeda é um código alfabético ISO 4217. Duas propriedades tomam classes ELI como alcance. `localEcliIdentifier` copia a forma do ECLI; AR não é um código de país ECLI. `aknElement` nomeia um elemento de Akoma Ntoso 3.0 e não serializa a decisão. A [AR-LEKO-JUR](https://w3id.org/arleko-jur) partilha a distinção entre caso e causa por `seeAlso`.

Citação: ar-leko. AR-LEKO-IUS 0.5.0. Ontologia da jurisprudência argentina. https://w3id.org/arleko/ius/0.5.0
