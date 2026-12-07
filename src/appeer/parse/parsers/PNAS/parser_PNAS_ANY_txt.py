"""Strict parser for current PNAS (www.pnas.org) article pages."""

import functools

from appeer.parse.metadata import normalize_doi, normalize_whitespace
from appeer.parse.parsers.parser import Parser
from appeer.parse.parsers import soup_utils
from appeer.parse.parsers.structured import (
    atypon_abstract,
    atypon_authors,
    atypon_history_date,
    pnas_editor_note_date,
    first_meta,
    normalize_date,
)


class Parser_PNAS_ANY_txt(Parser,
        publisher_code='PNAS', journal_code='ANY', data_type='txt'):
    """Parse complete metadata from current PNAS HTML."""

    @staticmethod
    def check_publisher_journal(input_data, parser='html.parser'):
        soup, exception = soup_utils.convert_2_soup(input_data, parser=parser)
        if exception:
            return False, exception
        doi = normalize_doi(first_meta(soup, 'citation_doi', 'publication_doi'))
        return (
            first_meta(soup, 'dc.Publisher') == 'National Academy of Sciences'
            and bool(doi) and doi.startswith('10.1073/')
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
        return doi if doi and doi.startswith('10.1073/') else None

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
        return (atypon_history_date(self._input_data, 'Received')
                or pnas_editor_note_date(self._input_data, 'received'))

    @functools.cached_property
    def accepted(self):
        return (atypon_history_date(self._input_data, 'Accepted')
                or pnas_editor_note_date(self._input_data, 'accepted'))

    @functools.cached_property
    def published(self):
        return (atypon_history_date(self._input_data, 'Published online')
                or atypon_history_date(self._input_data, 'Published in issue'))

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
        """Abstract as plain text (the Significance statement is excluded)."""

        return atypon_abstract(self._input_data)
