"""Strict parser for current American Meteorological Society article pages."""

import functools

from appeer.parse.metadata import normalize_doi, normalize_whitespace
from appeer.parse.parsers.parser import Parser
from appeer.parse.parsers import soup_utils
from appeer.parse.parsers.structured import (
    first_meta,
    meta_values,
    normalize_date,
)


class Parser_AMS_ANY_txt(Parser,
        publisher_code='AMS', journal_code='ANY', data_type='txt'):
    """Parse complete metadata from current journals.ametsoc.org HTML."""

    @staticmethod
    def check_publisher_journal(input_data, parser='html.parser'):
        soup, exception = soup_utils.convert_2_soup(input_data, parser=parser)
        if exception:
            return False, exception
        doi = normalize_doi(first_meta(soup, 'citation_doi', 'dc.identifier'))
        return (
            first_meta(soup, 'citation_publisher')
            == 'American Meteorological Society'
            and bool(doi) and doi.startswith('10.1175/')
            and bool(first_meta(soup, 'citation_title')),
            None,
        )

    def _metadata_value(self, css_class):
        """Return the text of the ``dd`` in the ``dl`` with *css_class*."""

        for item in self._input_data.find_all('dl', class_=css_class):
            value = item.find('dd')
            if value is not None:
                return normalize_whitespace(value.get_text(' '))
        return None

    @functools.cached_property
    def _authors(self):
        """Names from citation_author; affiliations from the author pop-ups."""

        names = meta_values(self._input_data, 'citation_author')
        if not names:
            return None, None
        found = {}
        for link in self._input_data.find_all(
                'span', attrs={'data-testid': 'author-name'}):
            name = normalize_whitespace(link.get_text(' '))
            if not name or name in found:
                continue
            popup = link.find_next_sibling('div', class_='contributor-details-pop-up')
            block = popup.find(
                'span', class_='contributor-details-pop-up-affiliation') if popup else None
            values = []
            if block is not None:
                parts = block.find_all('affiliation') or block.find_all(
                    'span', class_='text')
                for part in parts:
                    value = normalize_whitespace(part.get_text(' '))
                    if value and value not in values:
                        values.append(value)
            found[name] = values
        affiliations = [found.get(name, []) for name in names]
        if not all(affiliations):
            return names, None
        return names, affiliations

    @functools.cached_property
    def doi(self):
        doi = normalize_doi(first_meta(
            self._input_data, 'citation_doi', 'dc.identifier'))
        return doi if doi and doi.startswith('10.1175/') else None

    @functools.cached_property
    def publisher(self):
        return normalize_whitespace(first_meta(
            self._input_data, 'citation_publisher'))

    @functools.cached_property
    def journal(self):
        return normalize_whitespace(first_meta(
            self._input_data, 'citation_journal_title'))

    @functools.cached_property
    def title(self):
        return normalize_whitespace(first_meta(
            self._input_data, 'citation_title'))

    @functools.cached_property
    def publication_type(self):
        return self._metadata_value('articlecategory')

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
        return self._metadata_value('date-received')

    @functools.cached_property
    def accepted(self):
        return self._metadata_value('date-accepted')

    @functools.cached_property
    def published(self):
        return self._metadata_value('date-published-online')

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

        Only the paragraphs under the "Abstract" heading are returned; a
        following "Significance Statement" is excluded.
        """

        section = self._input_data.find('section', class_='abstract')
        if section is None:
            return None
        paragraphs = []
        in_abstract = False
        for element in section.find_all(['h2', 'h3', 'h4', 'p']):
            if element.name in ('h2', 'h3', 'h4'):
                in_abstract = normalize_whitespace(
                    element.get_text(' ')) == 'Abstract'
                continue
            if in_abstract:
                text = normalize_whitespace(element.get_text())
                if text:
                    paragraphs.append(text)
        return '\n\n'.join(paragraphs) or None
