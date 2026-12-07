"""Strict parser for current Science (www.science.org) article pages."""

import functools

from appeer.parse.metadata import normalize_doi, normalize_whitespace
from appeer.parse.parsers.parser import Parser
from appeer.parse.parsers import soup_utils
from appeer.parse.parsers.structured import (
    atypon_abstract,
    atypon_authors,
    atypon_history_date,
    first_meta,
    normalize_date,
)


class Parser_AAAS_ANY_txt(Parser,
        publisher_code='AAAS', journal_code='ANY', data_type='txt'):
    """Parse complete metadata from current Science HTML."""

    @staticmethod
    def check_publisher_journal(input_data, parser='html.parser'):
        soup, exception = soup_utils.convert_2_soup(input_data, parser=parser)
        if exception:
            return False, exception
        doi = normalize_doi(first_meta(soup, 'citation_doi', 'publication_doi'))
        return (
            first_meta(soup, 'dc.Publisher')
            == 'American Association for the Advancement of Science'
            and bool(doi) and doi.startswith('10.1126/')
            and bool(first_meta(soup, 'citation_title', 'dc.Title')),
            None,
        )

    @functools.cached_property
    def _authors(self):
        return atypon_authors(self._input_data)

    @functools.cached_property
    def doi(self):
        doi = normalize_doi(first_meta(
            self._input_data, 'citation_doi', 'publication_doi'))
        return doi if doi and doi.startswith('10.1126/') else None

    @functools.cached_property
    def publisher(self):
        return normalize_whitespace(first_meta(self._input_data, 'dc.Publisher'))

    @functools.cached_property
    def journal(self):
        return normalize_whitespace(first_meta(
            self._input_data, 'citation_journal_title'))

    @functools.cached_property
    def title(self):
        return normalize_whitespace(first_meta(
            self._input_data, 'citation_title', 'dc.Title'))

    @functools.cached_property
    def publication_type(self):
        panel = self._input_data.find(class_='meta-panel__type')
        return normalize_whitespace(
            (panel.get_text(' ') if panel else None)
            or first_meta(self._input_data, 'dc.Type'))

    @functools.cached_property
    def author_names(self):
        names, _ = self._authors
        return names

    @functools.cached_property
    def no_of_authors(self):
        return len(self.author_names) if self.author_names else None

    @functools.cached_property
    def affiliations(self):
        _, affiliations = self._authors
        return affiliations

    @functools.cached_property
    def received(self):
        return atypon_history_date(self._input_data, 'Received')

    @functools.cached_property
    def accepted(self):
        return atypon_history_date(self._input_data, 'Accepted')

    @functools.cached_property
    def published(self):
        return (atypon_history_date(self._input_data, 'Published online')
                or atypon_history_date(self._input_data, 'Published in print'))

    @functools.cached_property
    def normalized_received(self):
        return normalize_date(self.received)

    @functools.cached_property
    def normalized_accepted(self):
        return normalize_date(self.accepted)

    @functools.cached_property
    def normalized_published(self):
        return normalize_date(self.published)

    @functools.cached_property
    def abstract(self):
        """Abstract as plain text.

        The Editor's summary and the structured one-page abstract of
        Research Articles are separate sections and are excluded.
        """

        return atypon_abstract(self._input_data)
