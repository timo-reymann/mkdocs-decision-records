import dataclasses
import datetime
import re

from frontmatter import Post
from mkdocs.structure.files import File
from mkdocs.structure.pages import Page

from mkdocs_decision_records._markdown_utils import extract_first_h1


# MADR writes a superseded decision as "superseded by ADR-0123" in the status
# field (optionally as a markdown link, e.g. "superseded by [ADR-0123](...)")
# instead of using a separate `superseded_by` frontmatter key.
MADR_SUPERSEDED_STATUS_RE = re.compile(
    r"^superseded\s+by\s+(?:\[ADR[-_ ]?|ADR[-_ ])?(\d+)",
    re.IGNORECASE,
)

# The link form "superseded by [ADR-0123](0123-target.md)" carries the target
# document - the plugin cross-checks its effective id against the label id.
MADR_SUPERSEDED_LINK_RE = re.compile(
    r"^superseded\s+by\s+\[(?:ADR[-_ ]?)?\d+\]\(([^)]+)\)",
    re.IGNORECASE,
)

MADR_DECIDERS_ALIASES = ("decision-makers", "decision_makers")


class InvalidMetaDataError:
    def __init__(self, page: Page, field: str, message: str):
        self.field = field
        src_path = getattr(page, "src_path", None) or getattr(getattr(page, "file", None), "src_path", "unknown")
        self.message = (
            f"Invalid metadata for field '{field}' in {src_path}: {message}"
        )

    def __str__(self) -> str:
        return self.message

@dataclasses.dataclass(frozen=True)
class NormalizedDecisionRecord:
    file: File
    id: str
    title: str | None
    status: str
    date: datetime.date
    deciders: list[str]
    superseded_by: str | None = None
    superseded_by_link: str | None = None
    ticket: str | None = None

    def is_template(self):
        return int(self.id) == 0

    @property
    def has_multiple_deciders(self):
        return len(self.deciders) > 1


@dataclasses.dataclass
class RawDecisionRecord:
    _file: File
    _id: int | str | None
    title: str | None
    status: str | None
    superseded_by: int | None = None
    superseded_by_link: str | None = None
    date: datetime.date | None = None
    deciders: list[str] | None = None
    ticket: str | None = None

    @staticmethod
    def from_file(
        file: File,
        meta: Post | None,
        markdown: str | None = None,
        madr_format: bool = False,
    ) -> "RawDecisionRecord":
        if meta:
            markdown = meta.content
            meta = meta.to_dict()
        else:
            meta = file.page.meta
        if madr_format:
            meta = RawDecisionRecord._madr_meta_to_plugin_meta(meta, file)
        page_title = file.page.title if file.page is not None else None
        return RawDecisionRecord(
            _file=file,
            _id=meta.get("id", None),
            # MkDocs only derives page.title from the H1 after on_page_markdown,
            # so read the heading ourselves when there is no frontmatter title.
            title=meta.get("title", None)
            or page_title
            or extract_first_h1(markdown),
            status=meta.get("status", None) or "",
            superseded_by=meta.get("superseded_by", None),
            superseded_by_link=meta.get("superseded_by_link", None),
            date=meta.get("date", None),
            deciders=meta.get("deciders", None),
            ticket=meta.get("ticket", None),
        )

    @staticmethod
    def _madr_meta_to_plugin_meta(meta: dict, file: File) -> dict:
        """Map MADR-style frontmatter onto the plugin's native field set.

        MADR 3.0.0 documents carry ``status``, ``deciders``/``decision-makers``
        and ``date`` frontmatter, but no ``id``. The mapping:

        - ``status``: a list is collapsed to its first entry; the MADR
          convention ``superseded by ADR-0123`` (plain or as markdown link) is
          normalized to ``status: superseded`` plus ``superseded_by: 123``.
        - ``deciders``: ``decision-makers``/``decision_makers`` are accepted as
          aliases; a plain string is wrapped into a single-item list.
          MADR-only fields like ``consulted``/``informed`` are not merged in.
        - ``id``: falls back to the first number in the file name
          (e.g. ``0001-my-decision.md`` -> ``0001``) so the plugin's ID-based
          index/lookup logic keeps working; without a numeric file name the
          regular "id required" validation error surfaces. A file name whose
          number is ``0`` does *not* produce the reserved template id - only an
          explicit frontmatter ``id: 0`` marks a record as template.
        - ``date``: a quoted ISO date string is parsed into a real
          ``datetime.date`` so downstream date handling sees a consistent type.
        - MADR-only fields (``type``, ``tags``, ``consulted``, ``informed``)
          are simply ignored - they have no counterpart in the internal model.
        """
        meta = dict(meta)

        meta["status"] = RawDecisionRecord._madr_status(meta)
        deciders = RawDecisionRecord._madr_deciders(meta)
        if deciders is not None:
            meta["deciders"] = deciders

        if isinstance(meta.get("date", None), str):
            try:
                meta["date"] = datetime.date.fromisoformat(meta["date"])
            except ValueError:
                # Not ISO - leave the string so the date validation surfaces it.
                pass

        if meta.get("id", None) is None and file is not None:
            if match := re.search(r"\d+", file.name or ""):
                # The template id (0) is reserved - deriving it implicitly from
                # a file name like `0000-my-decision.md` would silently hide a
                # real decision from the indexes, so only nonzero numbers count.
                if int(match.group(0)) != 0:
                    meta["id"] = match.group(0)

        return meta

    @staticmethod
    def _madr_status(meta: dict) -> str | None:
        """Normalize the MADR status field, resolving 'superseded by ADR-n'."""
        status = meta.get("status", None)
        if isinstance(status, list):
            status = status[0] if status else None
        if isinstance(status, str):
            if link_match := MADR_SUPERSEDED_LINK_RE.match(status):
                meta["superseded_by_link"] = link_match.group(1)
            if match := MADR_SUPERSEDED_STATUS_RE.match(status):
                meta.setdefault("superseded_by", int(match.group(1)))
                return "superseded"
        return status

    @staticmethod
    def _madr_deciders(meta: dict) -> list[str] | None:
        """Resolve deciders from `deciders` or MADR's `decision-makers`."""
        deciders = meta.get("deciders", None)
        if deciders is None:
            deciders = next(
                (
                    meta[alias]
                    for alias in MADR_DECIDERS_ALIASES
                    if meta.get(alias, None) is not None
                ),
                None,
            )
        if isinstance(deciders, str):
            # MADR templates allow a single person as plain string
            deciders = [deciders.strip()] if deciders.strip() else None
        return deciders

    def display_id(self, padded_len: int) -> str:
        return format_decision_record_display_id(self._id, padded_len)

    def validate(
        self,
        validate_id_len: bool,
        padded_id_len: int,
        required_deciders_count: int,
    ) -> tuple[NormalizedDecisionRecord | None, list[InvalidMetaDataError]]:
        errors = []

        if self._id is None:
            errors.append(
                InvalidMetaDataError(self._file, "id", "Required, but not set.")
            )

        if (
            validate_id_len
            and self._id is not None
            and len(str(self._id)) != padded_id_len
        ):
            errors.append(
                InvalidMetaDataError(
                    self._file,
                    "id",
                    f"Expected length {padded_id_len}, but got {len(str(self._id))}.",
                )
            )

        if self.status is None or self.status == "":
            errors.append(
                InvalidMetaDataError(self._file, "status", "Required, but not set.")
            )

        if self.date is None or self.date == "":
            errors.append(
                InvalidMetaDataError(self._file, "date", "Required, but not set.")
            )

        if self.deciders and len(self.deciders) < required_deciders_count:
            errors.append(
                InvalidMetaDataError(
                    self._file,
                    "deciders",
                    f"At least {required_deciders_count} deciders are required for a decision",
                )
            )

        if len(errors) > 0:
            return None, errors

        if self.title:
            display_id = self.display_id(padded_id_len)
            for prefix in (display_id, str(self._id)):
                if self.title.startswith(prefix):
                    self.title = self.title[len(prefix) :].lstrip(" -_:.")
                    break

            self.title = f"{display_id} - {self.title}"

            if int(display_id) == 0:
                self.title = f"{display_id} - Template"

        if self.status == "superseded" and self.superseded_by is not None:
            superseded_by_id = int(self.superseded_by)
            superseded_by = format_decision_record_display_id(superseded_by_id, padded_id_len)
            superseded_by_link = self.superseded_by_link
        else:
            superseded_by = None
            superseded_by_link = None

        # At this point we have a valid decision record
        assert self.status is not None
        assert self.date is not None
        assert self._file is not None
        return NormalizedDecisionRecord(
            file=self._file,
            id=self.display_id(padded_id_len),
            superseded_by=superseded_by,
            superseded_by_link=superseded_by_link,
            title=self.title,
            status=self.status,
            date=self.date,
            deciders=self.deciders or [],
            ticket=self.ticket,
        ), []


def format_decision_record_display_id(_id: int | None, padded_len: int) -> str:
    if _id is None:
        id_int = 0
    else:
        id_int = int(_id)

    return f"{id_int:0{padded_len}d}"


def _require_meta(
    page: Page, field: str
) -> str | int | datetime.datetime | InvalidMetaDataError:
    val = page.meta.get(field, None)
    if val is None:
        return InvalidMetaDataError(page, field, "Required, but not set.")
    return val


def _id_matches_length(id_val: int | str, id_length: int) -> bool:
    if isinstance(id_val, int):
        return len(str(id_val)) <= id_length
    return len(id_val) == id_length
