# /arleko/ius/

Permanent identifiers for AR-LEKO-IUS, an OWL 2 ontology of Argentine case law. This directory sits under the existing `/arleko/` identifier.

- `https://w3id.org/arleko/ius` redirects to the current ontology.
- `https://w3id.org/arleko/ius/0.5.0` redirects to version 0.5.0.
- `https://w3id.org/arleko/ius/vocab` and `https://w3id.org/arleko/ius/territory` redirect to the same document.
- `https://w3id.org/arleko/ius/alignments` redirects to the alignment file.
- `https://w3id.org/arleko/ius/module/ar-b`, `ar-c`, `ar-x` and `supranacional` redirect to the jurisdiction modules.
- `https://w3id.org/arleko/ius/id/{recurso}/{ISO-3166-2}/{año}/{clave}` is the pattern for case-law individuals. This redirect file does not host them.

The ontology reuses OWL 2, Dublin Core, SKOS, ORG, PROV-O, FOAF and ADMS. Alignments, loaded separately, relate it to [AR-LEKO](https://w3id.org/arleko), [AR-LEKO-PER](https://w3id.org/arleko/per) and [AR-LEKO-JUR](https://w3id.org/arleko-jur). SHACL shapes validate instance data. Two properties take ELI classes as their range. The ECLI-shaped identifier is a local convention: AR is not a registered ECLI country code.

Documentation: <https://ar-leko.github.io/ar-leko-ius-ontology/>

Repository: <https://github.com/ar-leko/ar-leko-ius-ontology>

## Contact

- ar-leko
  - GitHub: [@ar-leko](https://github.com/ar-leko)
