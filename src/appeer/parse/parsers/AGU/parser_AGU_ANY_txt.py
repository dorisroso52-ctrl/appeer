"""Strict parser for current AGU journal pages on Wiley Online Library."""

import functools
import re

from appeer.parse.metadata import normalize_doi, normalize_whitespace
from appeer.parse.parsers.parser import Parser
from appeer.parse.parsers import soup_utils
from appeer.parse.parsers.structured import (
    block_text,
    citation_authors,
    first_meta,
    history_date,
    normalize_date,
)


AGU_DOI_PREFIXES = ('10.1029/', '10.1002/')

# Older AGU articles number their paragraphs: "[1] Text ..."
PARAGRAPH_NUMBER = re.compile(r'^\[\d+\]\s*', re.MULTILINE)


class Parser_AGU_ANY_txt(Parser,
        publisher_code='AGU', journal_code='ANY', data_type='txt'):
    """Parse complete metadata from current agupubs.onlinelibrary.wiley.com HTML."""

    @staticmethod
    def check_publisher_journal(input_data, parser='html.parser'):
        soup, exception = soup_utils.convert_2_soup(input_data, parser=parser)
        if exception:
            return False, exception
        doi = normalize_doi(first_meta(soup, 'citation_doi', 'dc.identifier'))
        return (
            first_meta(soup, 'og:site_name') == 'AGU Journals'
            and first_meta(soup, 'citation_publisher') == 'John Wiley & Sons, Ltd'
            and bool(doi) and doi.startswith(AGU_DOI_PREFIXES)
            and bool(first_meta(soup, 'citation_title')),
            None,
        )

    @functools.cached_property
    def _authors(self):
        return citation_authors(self._input_data)

    @functools.cached_property
    def doi(self):
        doi = normalize_doi(first_meta(
            self._input_data, 'citation_doi', 'dc.identifier'))
        return doi if doi and doi.startswith(AGU_DOI_PREFIXES) else None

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
        heading = self._input_data.find('span', class_='primary-heading')
        return normalize_whitespace(heading.get_text(' ')) if heading else None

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
        return history_date(self._input_data, 'Manuscript received')

    @functools.cached_property
    def accepted(self):
        return history_date(self._input_data, 'Manuscript accepted')

    @functools.cached_property
    def published(self):
        return (history_date(self._input_data, 'Version of Record online')
                or normalize_whitespace(first_meta(
                    self._input_data, 'citation_online_date')))

    @functools.cached_property
    def normalized_received(self):
        return normalize_date(self.received)

    @functools.cached_property
    def normalized_accepted(self):
        return normalize_date(self.accepted)

    @functools.cached_property
    def normalized_published(self):
        value = normalize_date(self.published)
        if value is None and self.published:
            value = normalize_date(self.published.replace('/', '-'))
        return value

    @functools.cached_property
    def abstract(self):
        """Abstract as plain text.

        The Plain Language Summary and Key Points are separate sections and
        are excluded; paragraph numbers such as "[1]" are removed.
        """

        for section in self._input_data.find_all(
                'section', class_='article-section__abstract'):
            heading = section.find(['h2', 'h3'])
            if heading is None or normalize_whitespace(
                    heading.get_text(' ')) != 'Abstract':
                continue
            text = block_text(section.find(
                'div', class_='article-section__content'))
            return PARAGRAPH_NUMBER.sub('', text) if text else None
        return None
