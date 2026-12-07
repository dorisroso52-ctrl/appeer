"""Offline tests for the AGU, AMS, PNAS, AAAS and added Elsevier journals.

The fixtures are trimmed copies of article pages saved in a browser in
December 2026: only the meta tags and page blocks read by the parsers were
kept, because the saved pages also contained session data and full text.
The expected values were checked against the article pages; titles and
abstracts against Scopus records, and the received/accepted dates of
10.1029/2022GL098035 and 10.1073/pnas.2208993119 against Crossref. Older
PNAS pages give the dates only in the editor note under the author list.
"""

from pathlib import Path

import pytest

from appeer.parse.parsers.preparser import Preparser


FIXTURES = Path(__file__).parent / 'fixtures'


EXPECTED = {
    'agu_grl_2013_article.html': {
        'parser': 'Parser_AGU_ANY_txt',
        'doi': '10.1002/grl.50127',
        'normalized_publisher': 'American Geophysical Union',
        'normalized_journal': 'Geophysical Research Letters',
        'publication_type': 'Regular Article',
        'normalized_received': '2012-11-16',
        'normalized_accepted': '2012-12-24',
        'normalized_published': '2013-02-25',
        'no_of_authors': 4,
        'abstract_start': 'A defining characteristic of fractured rocks',
        'abstract_end': 'realistic seismic models of such media are needed.',
    },
    'agu_grl_2022_article.html': {
        'parser': 'Parser_AGU_ANY_txt',
        'doi': '10.1029/2022gl098035',
        'normalized_publisher': 'American Geophysical Union',
        'normalized_journal': 'Geophysical Research Letters',
        'publication_type': 'Research Letter',
        'normalized_received': '2022-02-02',
        'normalized_accepted': '2022-09-04',
        'normalized_published': '2022-09-16',
        'no_of_authors': 6,
        'abstract_start': '28 snowpack samples were collected across',
        'abstract_end': 'on pH and P(HONO)(g) of snowmelt.',
    },
    'ams_jpo_2020_article.html': {
        'parser': 'Parser_AMS_ANY_txt',
        'doi': '10.1175/jpo-d-19-0238.1',
        'normalized_publisher': 'American Meteorological Society',
        'normalized_journal': 'Journal of Physical Oceanography',
        'publication_type': 'Research Article',
        'normalized_received': '2019-09-27',
        'normalized_accepted': '2020-01-22',
        'normalized_published': '2020-04-01',
        'no_of_authors': 3,
        'abstract_start': 'Lagrangian ocean drifters provide highly',
        'abstract_end': 'effect of seasonality in the Gulf of Mexico.',
    },
    'ams_jpo_2024_article.html': {
        'parser': 'Parser_AMS_ANY_txt',
        'doi': '10.1175/jpo-d-23-0153.1',
        'normalized_publisher': 'American Meteorological Society',
        'normalized_journal': 'Journal of Physical Oceanography',
        'publication_type': 'Research Article',
        'normalized_received': '2023-08-02',
        'normalized_accepted': '2024-03-19',
        'normalized_published': '2024-06-10',
        'no_of_authors': 2,
        'abstract_start': 'The ocean surrounding Antarctica',
        'abstract_end': 'a fresh shelf regime everywhere else.',
    },
    'pnas_2022_article.html': {
        'parser': 'Parser_PNAS_ANY_txt',
        'doi': '10.1073/pnas.2208993119',
        'normalized_publisher': 'National Academy of Sciences',
        'normalized_journal': 'Proceedings of the National Academy of Sciences',
        'publication_type': 'Research Article',
        'normalized_received': '2022-06-02',
        'normalized_accepted': '2022-09-26',
        'normalized_published': '2022-10-17',
        'no_of_authors': 9,
        'abstract_start': 'Multiple membrane-shaping and remodeling',
        'abstract_end': 'proteins in membrane remodeling processes.',
    },
    'pnas_2010_edited_article.html': {
        'parser': 'Parser_PNAS_ANY_txt',
        'doi': '10.1073/pnas.1000318107',
        'normalized_publisher': 'National Academy of Sciences',
        'normalized_journal': 'Proceedings of the National Academy of Sciences',
        'publication_type': 'Research Article',
        'normalized_received': '2010-01-18',
        'normalized_accepted': '2010-05-04',
        'normalized_published': '2010-05-24',
        'no_of_authors': 2,
        'abstract_start': 'Formation of tubular structures relies',
        'abstract_end': 'fetal Leydig cells during testis cord morphogenesis.',
    },
    'pnas_2015_contributed_article.html': {
        'parser': 'Parser_PNAS_ANY_txt',
        'doi': '10.1073/pnas.1518298112',
        'normalized_publisher': 'National Academy of Sciences',
        'normalized_journal': 'Proceedings of the National Academy of Sciences',
        'publication_type': 'Research Article',
        'normalized_received': '2015-07-13',
        'normalized_accepted': '2015-09-15',
        'normalized_published': '2015-10-19',
        'no_of_authors': 9,
        'abstract_start': 'The origins of formation of an intermedi',
        'abstract_end': 'and lead to a procedure for their prevention.',
    },
    'science_2016_research_article.html': {
        'parser': 'Parser_AAAS_ANY_txt',
        'doi': '10.1126/science.aaf3010',
        'normalized_publisher': 'American Association for the Advancement of Science',
        'normalized_journal': 'Science',
        'publication_type': 'Research Article',
        'normalized_received': '2016-02-05',
        'normalized_accepted': '2016-06-22',
        'normalized_published': '2016-09-02',
        'no_of_authors': 12,
        'abstract_start': 'The surface of dwarf planet Ceres',
        'abstract_end': 'extended contact with ice or liquid H2O.',
    },
    'science_2011_report.html': {
        'parser': 'Parser_AAAS_ANY_txt',
        'doi': '10.1126/science.1198793',
        'normalized_publisher': 'American Association for the Advancement of Science',
        'normalized_journal': 'Science',
        'publication_type': 'Report',
        'normalized_received': '2010-10-07',
        'normalized_accepted': '2010-11-18',
        'normalized_published': '2011-01-07',
        'no_of_authors': 5,
        'abstract_start': 'Ammonites are prominent in macroevolutionary',
        'abstract_end': 'end of the Cretaceous/early Paleogene.',
    },
    'elsevier_epsl_2021_article.html': {
        'parser': 'Parser_ELS_ANY_txt',
        'doi': '10.1016/j.epsl.2021.116742',
        'normalized_publisher': 'Elsevier',
        'normalized_journal': 'Earth and Planetary Science Letters',
        'publication_type': 'Short communication',
        'normalized_received': '2020-02-24',
        'normalized_accepted': '2021-01-02',
        'normalized_published': '2021-01-22',
        'no_of_authors': 2,
        'abstract_start': 'Episodes of tectonic tremor are observed',
        'abstract_end': 'can be estimated as 3.7×10−12 m2.',
    },
    'elsevier_ecss_2012_article.html': {
        'parser': 'Parser_ELS_ANY_txt',
        'doi': '10.1016/j.ecss.2011.12.027',
        'normalized_publisher': 'Elsevier',
        'normalized_journal': 'Estuarine, Coastal and Shelf Science',
        'publication_type': 'Research article',
        'normalized_received': '2011-06-23',
        'normalized_accepted': '2011-12-25',
        'normalized_published': '2012-01-02',
        'no_of_authors': 5,
        'abstract_start': 'Rising sea-surface temperatures (SSTs)',
        'abstract_end': 'involved in the biological changes detected.',
    },
}


def parse(fixture_name):
    path = str(FIXTURES / fixture_name)
    parser_class, _ = Preparser(path).determine_parser()
    assert parser_class is not None
    return parser_class(path)


@pytest.mark.parametrize('fixture_name', sorted(EXPECTED))
def test_added_publisher_article(fixture_name):
    expected = EXPECTED[fixture_name]
    parser = parse(fixture_name)

    assert parser.__class__.__name__ == expected['parser']
    assert parser.success
    assert parser.invalid_fields == []
    assert parser.warnings == []
    for field in ('doi', 'normalized_publisher', 'normalized_journal',
                  'publication_type', 'normalized_received',
                  'normalized_accepted', 'normalized_published',
                  'no_of_authors'):
        assert parser.metadata[field] == expected[field], field
    assert len(parser.affiliations) == parser.no_of_authors
    assert parser.abstract.startswith(expected['abstract_start'])
    assert parser.abstract.endswith(expected['abstract_end'])
    assert not parser.abstract.startswith('Abstract')


def test_agu_abstract_drops_paragraph_numbers():
    assert not parse('agu_grl_2013_article.html').abstract.startswith('[1]')


def test_agu_abstract_excludes_plain_language_summary():
    abstract = parse('agu_grl_2022_article.html').abstract
    assert 'Nitrous acid (HONO) is an important trace gas' not in abstract


def test_ams_abstract_excludes_significance_statement():
    abstract = parse('ams_jpo_2024_article.html').abstract
    assert abstract.count('\n\n') == 0


def test_pnas_abstract_excludes_significance():
    abstract = parse('pnas_2022_article.html').abstract
    assert not abstract.startswith('Significance')
    assert abstract.count('\n\n') == 0


def test_science_abstract_excludes_structured_abstract():
    abstract = parse('science_2016_research_article.html').abstract
    assert 'INTRODUCTION' not in abstract
    assert 'RATIONALE' not in abstract


def test_elsevier_abstract_excludes_highlights():
    abstract = parse('elsevier_epsl_2021_article.html').abstract
    assert 'Propose an alternative workflow' not in abstract


def test_academic_press_imprint_is_elsevier():
    parser = parse('elsevier_ecss_2012_article.html')
    assert parser.publisher == 'Academic Press'
    assert parser.normalized_publisher == 'Elsevier'


def test_pnas_article_without_any_dates_is_not_committed(tmp_path):
    path = FIXTURES / 'pnas_2010_edited_article.html'
    page = path.read_text(encoding='utf-8')
    start = page.index('<div class="core-editor-notes">')
    end = page.index('</div></div>', start) + len('</div></div>')
    stripped = tmp_path / 'pnas_without_dates.html'
    stripped.write_text(page[:start] + page[end:], encoding='utf-8')
    parser_class, _ = Preparser(str(stripped)).determine_parser()
    parser = parser_class(str(stripped))

    assert parser.__class__.__name__ == 'Parser_PNAS_ANY_txt'
    assert not parser.success
    assert set(parser.invalid_fields) == {
        'received', 'accepted', 'normalized_received', 'normalized_accepted'}