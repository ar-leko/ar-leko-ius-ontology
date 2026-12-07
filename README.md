# AR-LEKO-IUS — Ontología de la jurisprudencia argentina

**Ontology of Argentine Case Law.** Ontología OWL 2 de la jurisprudencia argentina: causas, expedientes, resoluciones y los órganos que las dictan. Es un esquema de la web semántica para construir grafos de conocimiento de jurisprudencia. Versión 0.5.0. Licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Idiomas: castellano (`es`), inglés (`en`) y portugués (`pt`).

**Comentário (português).** A AR-LEKO-IUS é uma ontologia OWL 2 da jurisprudência argentina. Descreve causas, autos, decisões e a sua anatomia, os órgãos que decidem e os vocabulários de competência, instância e procedimento. As normas citadas ligam-se à AR-LEKO. O castelhano é o idioma principal.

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

`ius:ProsecutionCase` y `ius:CourtCase` son subclases disjuntas de `ius:Case`. `ius:Caso` y `ius:Causa` siguen como IRI equivalentes y en desuso. `ius:Case` y `ius:CaseFile` son subclases de `prov:Entity`. La persona humana es `ius:NaturalPerson`, la misma de AR-LEKO-PER. El rol no es una clase de persona: vive en `ius:Participation` o en `ius:Appointment`. Esa participación no es la ficha. El órgano es subclase de `org:Organization`. La secretaría es dependencia y órgano del sistema de justicia.

### 2.2. Propiedades principales

**Órgano y territorio**
- `belongsToOrder`, `hasSubjectMatterJurisdiction`, `instanceLevel`
- `partOfBody`, `reviewsBody`, `locatedIn`, `judicialDistrict`
- `bodyName`, `ecliCourtCode`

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

`ecliIdentifier` copia la sintaxis `ECLI:AR:[código de tribunal]:[año]:[id]` y es subpropiedad de `dcterms:identifier`. El código de tribunal va en `ecliCourtCode`. ECLI es un esquema de la Unión Europea y AR no es un código de país registrado: el literal es una convención local, no un ECLI.

### 2.4. Núcleo y módulos

El núcleo (`ius:`, `iusv:`) no absorbe el nombre de cada provincia. Un fuero fusionado que ya es nacional, como civil y comercial, queda en el núcleo y cuelga de los fueros atómicos con `skos:broader`. El fuero, el órgano y el trámite que solo usa una jurisdicción van en `modules/`, con `skos:broadMatch` hacia el núcleo, y con sus propias formas.

| Módulo | Qué trae | Mapeo |
| :--- | :--- | :--- |
| [`modules/ar-b/`](modules/ar-b/pba.ttl) | Fueros civil y comercial, contencioso administrativo y familia; juicio de apremio; Suprema Corte de Buenos Aires | `broadMatch` a los fueros y al trámite del núcleo. Nivel provincial y orden provincial |
| [`modules/ar-c/`](modules/ar-c/caba.ttl) | Contencioso administrativo y tributario; penal, contravencional y de faltas; juicio de faltas; Tribunal Superior de la Ciudad | `broadMatch` a los fueros atómicos. Nivel de Ciudad Autónoma, sin orden |
| [`modules/ar-x/`](modules/ar-x/cordoba.ttl) | Civil y comercial, familia, juicio abreviado y Tribunal Superior de Córdoba | `broadMatch` al núcleo. Nivel provincial y orden provincial |
| [`modules/supranacional/`](modules/supranacional/supranacional.ttl) | Corte Interamericana y Tribunal Permanente de Revisión del Mercosur | Nivel supranacional y orden interamericano o del Mercosur. No son una corte suprema argentina y no llevan poder |

Cada módulo declara `owl:imports` del núcleo. El núcleo no importa los módulos. Los IRI son `https://w3id.org/arleko/ius/module/ar-b`, `ar-c`, `ar-x` y `supranacional`. Las formas de cada uno están al lado del Turtle. Una provincia que todavía no tiene módulo se agrega del mismo modo: no se abre una clase nueva en el núcleo.

## 3. Dublin Core y compatibilidad

La ontología, como recurso, lleva `dcterms:title`, `description`, `creator`, `publisher`, `created`, `modified`, `issued`, `license`, `rights`, `language`, `subject`, `identifier`, `hasVersion`, `bibliographicCitation`, `conformsTo` y `relation`. El idioma está en Library of Congress (ISO 639-1) y en Lexvo (ISO 639-3).

En los datos, Dublin Core se usa cuando el rango coincide:

| Dato | Propiedad | Dublin Core |
| :--- | :--- | :--- |
| Carátula | `caseCaption` | `dcterms:title` |
| Fechas de acto, inicio, hechos, resolución, notificación, firmeza y publicación | `eventDate` y las fechas que la especializan | `dcterms:date` |
| Cita legible | `preferredCitation` | `dcterms:bibliographicCitation` |
| Identificador de forma ECLI, y el valor del identificador | `ecliIdentifier`, `identifierValue` | `dcterms:identifier` |
| Materia como concepto | `hasSubject` | `dcterms:subject` |
| Idioma como recurso | `expressedIn` | `dcterms:language` |
| Fuente como recurso | `derivedFromSource` | `dcterms:source` |

`decisionLanguage`, `keyword` y `sourceURL` son atajos literales. No se declaran subpropiedades de Dublin Core porque el rango no coincide: `dcterms:language` espera un recurso de lengua, no una etiqueta.

La compatibilidad con los otros proyectos está en [`alignments/arleko-ius-alignments.ttl`](alignments/arleko-ius-alignments.ttl). No hay `owl:imports`. Cargar ese archivo activa las subclases.

| Proyecto | Qué se comparte | Qué no se funde |
| :--- | :--- | :--- |
| AR-LEKO | `citedNorm` e `interpretsNorm` apuntan a `arleko:Norma`. `citedProvision` y `chargeBasis` apuntan a `arleko:UnidadNormativa`. `citedVersion` apunta a `arleko:Version`. `TerritorialUnit` es subclase de `arleko:UnidadTerritorial` en las alineaciones. Los niveles de gobierno coinciden con `arlekov:NivelJurisdiccion`. | `Province` no es `arleko:Jurisdiccion`. El territorio y el orden jurídico son dimensiones distintas. `ResolvingBody` no es `arleko:OrganoEmisor`: una acordada puede ser una norma, el tribunal no lo es por el solo hecho de sentenciar. |
| AR-LEKO-PER | En las alineaciones, `NaturalPerson` es subclase de `arper:NaturalPerson` y `LegalEntity` de `arper:LegalPerson`. `ResolvingBody` es subclase de `arper:Organization`. `taxId` remite a `fiscal:hasTaxIdentifier` sin afirmar el identificador. | `Participation` y el cargo no son la ficha. Participar en el expediente no crea otra persona ni asigna el rol. |
| AR-LEKO-JUR | `ProsecutionCase` se ve con `arlekojur:Caso` y `CourtCase` con `arlekojur:Causa`. `originatingProsecutionCase` se ve con `casoOrigen`. Los IRI en desuso conservan el mismo `seeAlso`. `CaseFile` se ve con `Expediente`. | No hay `owl:equivalentClass` ni subclase. La estadística de JUR es anónima. La jurisprudencia puede identificar el expediente. |

`dcterms:conformsTo` nombra OWL 2, Dublin Core, SKOS, ORG, PROV-O, FOAF, ADMS y AR-LEKO. El territorio de primer orden usa ISO 3166-2:AR. `citesELI` e `interpretsProvision` toman clases ELI como rango cuando la norma ya tiene un IRI ELI; eso no es conformidad con la ontología ELI. `aknElement` guarda solo un nombre que existe en Akoma Ntoso 3.0 (`judgment`, `doc`, `motivation`, `judgmentSummary`, `opinion`) y no serializa el documento. No hay reglas LegalRuleML.

## 4. Validación

Las formas SHACL de datos están en `shapes/arleko-ius-shapes.ttl`, aparte de la ontología. Cada módulo trae la suya. Comprueban instancias, no el archivo de la ontología. Ahí van las restricciones de negocio: una resolución sin órgano o sin fecha, un identificador sin esquema, una moneda que no es ISO 4217, un fuero o una materia de la clase equivocada. La ontología no las declara como `owl:Restriction`.

En OWL quedan los axiomas de estructura. La persona humana, la persona jurídica y el ente sin personería son disjuntos, y también lo son el ente público y el privado, la provincia y la Ciudad Autónoma, el caso y el expediente, y el acto y su texto. `partOfBody` es transitiva. `hasFile`/`inCase`, `hasParticipation`/`participationIn`, `hasText`/`isTextOf`, `hasDesignation`/`designationOf` y `hasLegalBasis`/`citingDecision` son inversas. `decisionDate` especializa solo `eventDate`. `derivedFromSource` tiene rango `prov:Entity`. `hasIdentifier` alcanza también al órgano y a la publicación. `claimCurrency` y `sanctionCurrency` son `ius:ISO4217Code`. Las propiedades que servían a varias clases ya no tienen un dominio de unión: esa unión clasificaba al sujeto como miembro anónimo de todas ellas.

El grafo de datos debe incluir `ontology/arleko-ius-0.5.0.ttl`. pySHACL se ejecuta sin inferencia OWL: la instancia se tipea con la clase que exige la forma. Una advertencia no invalida el informe; un incumplimiento sí.

El archivo de la ontología, sin instancias de caso ni de causa, es conforme. También lo es `tests/data/valido.ttl`, un amparo ante la Corte tipado como `CourtCase`, con nivel nacional, orden federal y función judicial. La batería `tests/test_shapes.py` tiene 19 pruebas y terminó sin fallos. Incluye los cuatro módulos. `tests/test_competency.py` agrega las preguntas sobre los cinco fueros.

Para repetirla:

```bash
python3 -m venv .venv
.venv/bin/pip install pyshacl
.venv/bin/python -m unittest tests.test_shapes tests.test_competency
```

El perfil cubre estas comprobaciones:

- `Case`, `ProsecutionCase`, `CourtCase` y los IRI en desuso `Caso` y `Causa`: `hasNature` obligatoria y única; al menos un `hasFile`. Si `hasFile` e `inCase` están afirmados, no pueden contradecirse.
- `CaseFile`: `inCase` y `handledBy` obligatorios y únicos. `caseYear` es `xsd:gYear` y `filingDate` es `xsd:date`.
- `Decision`: `inFile`, `issuedBy` y `decisionDate` obligatorios y únicos. `decisionDate` es `xsd:date`.
- `DecisionText`: `isTextOf` obligatorio y único. `isAnonymized` es booleano y `decisionLanguage` es `xsd:language`.
- `LegalBasisCitation`: `citationFunction` obligatoria. `citedNorm` y `citedVersion`, si están, son IRI.
- `Participation`: `participant` es un `Agent` y `participantRole` es un `ParticipantRole`.
- `Identifier`: `identifierValue` y `identifierScheme` obligatorios y únicos. `hasIdentifier` de la causa, el expediente, la resolución, el órgano y la publicación exige un `Identifier`.
- `Claim` y `Sanction`: la moneda, si está, es un código alfabético ISO 4217 de tres letras.
- `ResolvingBody`: si el orden y el nivel están los dos, tienen que coincidir. Si la función y el poder están los dos, no pueden contradecirse. Un fuero de módulo sin `skos:broadMatch` no pasa la forma de ese módulo.

El Turtle vigente se parseó con RDFLib: 4.630 tripletas, 145 clases, 127 propiedades de objeto, 65 propiedades de datos, 2 propiedades de anotación, 326 conceptos SKOS, 39 esquemas y 24 unidades de primer orden. Las clases de vocabulario tienen individuos. Esa comprobación confirma que el archivo es Turtle válido. Las alineaciones suman 49 tripletas y también parsean. Las 26 pruebas de `tests/test_shapes.py` y `tests/test_competency.py` pasan. El ejemplo válido es una causa judicial, no un caso del ministerio público.

## 5. Límites del modelo

- La materia es una lista nacional de dos niveles, no el catálogo de cada tipo penal. Un valor más fino se cuelga con `skos:broader`.
- El padrón de localidades no está cargado. `geographicCode` guarda el indicador del INDEC o de otro estándar geográfico argentino. Las 23 provincias y la Ciudad Autónoma usan ISO 3166-2.
- El núcleo no instancia juzgados ni fiscalías. Los módulos de Buenos Aires, de la Ciudad, de Córdoba y el supranacional traen el tribunal de cierre de cada uno, no el padrón. El resto de las provincias todavía no tiene módulo.
- `CourtRegistry` es órgano del sistema de justicia y también dependencia. Una secretaría no sentencia por ser secretaría.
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

`recurso` es `case`, `file`, `decision`, `text`, `organ` o `person`. La persona que ya tiene ficha en AR-LEKO-PER usa el IRI de esa ficha. Esta versión 0.5.0 no aloja esos individuos: el redirect de w3id sirve la ontología, los vocabularios, el territorio, las alineaciones y los módulos. Los cinco casos de prueba usan `https://example.org/arleko-ius/id/` para no acuñar un IRI que todavía no resuelve.

La versión sigue en 0.5.0 y no está publicada. Un IRI que cambia de nombre queda con `owl:deprecated true` y, si es la misma clase o la misma propiedad, con `owl:equivalentClass` o `owl:equivalentProperty`. No se borra un IRI ya documentado. El registro de esta versión está en el comentario de la ontología.

Las preguntas de competencia están en `tests/test_competency.py` y corren sobre `tests/data/cinco-fueros.ttl`: civil, penal federal, laboral, contencioso de la Ciudad y familia. Preguntan cuántas causas hay por fuero, qué resolución aplica una norma, qué resolución tiene texto reservado y texto público, si la muestra lleva identificación tributaria y qué órgano de la Ciudad no declara orden.

---

## English summary

**AR-LEKO-IUS (Ontology of Argentine Case Law), version 0.5.0**, is an OWL 2 ontology serialized in RDF 1.1 Turtle. It describes Argentine case law: a prosecution case (`ProsecutionCase`) and a court case (`CourtCase`), case files, decisions and their texts, resolving bodies, and a national list of subject-matter jurisdictions. Cited legislation points to [AR-LEKO](https://w3id.org/arleko) (`arleko:Norma`, `arleko:UnidadNormativa`, `arleko:Version`) and is not redefined here. Spanish is the primary language. Local names of classes and properties stay in English, with Spanish, English and Portuguese labels. The 23 provinces and the Autonomous City of Buenos Aires are ISO 3166-2:AR individuals (`terr:`). A locality or municipality carries `geographicCode`, an INDEC gazetteer indicator or another Argentine geographic standard. The gazetteer itself is not loaded. The person is an AR-LEKO-PER person in the alignments file. The participation and the role are not.

Canonical IRI: <https://w3id.org/arleko/ius>. Version IRI: <https://w3id.org/arleko/ius/0.5.0>. Prefixes: `ius:` = `https://w3id.org/arleko/ius#`, `iusv:` = `https://w3id.org/arleko/ius/vocab#`. Current Turtle: <https://ar-leko.github.io/ar-leko-ius-ontology/ontology/arleko-ius.ttl>. HTML documentation: <https://ar-leko.github.io/ar-leko-ius-ontology/>. Language-model summaries: <https://ar-leko.github.io/ar-leko-ius-ontology/llms.txt> and <https://ar-leko.github.io/ar-leko-ius-ontology/llms-full.txt>.

The current Turtle file parses with RDFLib: **4,630 triples, 145 named classes, 127 object properties, 65 datatype properties, 326 SKOS concepts in 39 schemes, and 24 first-order territories**. Provincial fueros, organs and proceedings live in modules and map to the core with `skos:broadMatch`. `dcterms:conformsTo` lists only vocabularies the ontology uses. The ECLI-shaped identifier is a local convention, and `aknElement` names only elements that exist in Akoma Ntoso 3.0. Alignments are a separate file and are not imported. SHACL validation is implemented in `shapes/arleko-ius-shapes.ttl` and was run with pySHACL, without OWL inference. The ontology file alone conforms, and so does `tests/data/valido.ttl`. The suites `tests/test_shapes.py` and `tests/test_competency.py` have 26 tests and passed.

## Resumo em português

**AR-LEKO-IUS (Ontologia da jurisprudência argentina), versão 0.5.0**, é uma ontologia OWL 2 serializada em RDF 1.1 Turtle. Descreve a jurisprudência argentina: o caso do Ministério Público e a causa judicial, os autos, as decisões e a sua anatomia, os órgãos que decidem e a lista nacional de competências materiais. As normas citadas apontam para a [AR-LEKO](https://w3id.org/arleko) e não são redefinidas aqui. O castelhano é o idioma principal.

IRI canônico: <https://w3id.org/arleko/ius>. IRI da versão: <https://w3id.org/arleko/ius/0.5.0>. Prefixos: `ius:` = `https://w3id.org/arleko/ius#`, `iusv:` = `https://w3id.org/arleko/ius/vocab#`. Turtle vigente: <https://ar-leko.github.io/ar-leko-ius-ontology/ontology/arleko-ius.ttl>. Documentação HTML: <https://ar-leko.github.io/ar-leko-ius-ontology/>. Resumos para modelos: <https://ar-leko.github.io/ar-leko-ius-ontology/llms.txt> e <https://ar-leko.github.io/ar-leko-ius-ontology/llms-full.txt>.

O Turtle vigente foi analisado com RDFLib: **4.630 triplas, 145 classes, 127 propriedades de objeto, 65 propriedades de dados, 326 conceitos SKOS em 39 esquemas e 24 unidades territoriais de primeiro nível**. Os alinhamentos estão num arquivo separado e não são importados. A validação SHACL está em `shapes/arleko-ius-shapes.ttl` e foi executada com pySHACL, sem inferência OWL. O arquivo da ontologia, sozinho, está conforme, tal como `tests/data/valido.ttl`. As suítes `tests/test_shapes.py` e `tests/test_competency.py` têm 26 testes e passaram.
