"""Build static output locally. No server, remote access, or deployment logic."""
import argparse
import json
import re
import shutil
from pathlib import Path
from urllib.parse import urlsplit

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
try:
    from .catalog import citation, doi_url, prepare_catalog, validate_catalog
    from .people import profile_pages, validate_people
    from .seo import metadata, discovery_files
except ImportError:  # Direct invocation: python scripts/build.py
    from catalog import citation, doi_url, prepare_catalog, validate_catalog
    from people import profile_pages, validate_people
    from seo import metadata, discovery_files

ROOT = Path(__file__).resolve().parents[1]


def normalize_base(value):
    value = value.strip("/")
    if value and not re.fullmatch(r"[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*", value):
        raise ValueError("Base path must contain simple path segments, not a URL.")
    return "/" + value if value else ""


def site_url(value, base=""):
    if not isinstance(value, str) or not value:
        raise ValueError("Links must be nonempty strings.")
    parsed = urlsplit(value)
    if parsed.scheme:
        if parsed.scheme not in ("https", "http", "mailto"):
            raise ValueError("Unsupported link protocol.")
        return value
    if value.startswith("#"):
        return value
    if not value.startswith("/") or value.startswith("//") or ".." in value.split("/"):
        raise ValueError("Internal URLs must be absolute site paths without traversal.")
    return base + value


def load_data():
    return prepare_catalog({p.stem: json.loads(p.read_text()) for p in (ROOT / "src/data").glob("*.json")})


def validate(data):
    categories = {c["id"] for c in data["categories"]}
    for collection in ("people", "publications", "research"):
        seen = set()
        for record in data[collection]:
            key = record.get("id", "")
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key) or key in seen:
                raise ValueError(f"{collection}: invalid or duplicate id {key!r}")
            seen.add(key)
            if not set(record.get("categories", [])).issubset(categories | ({'other'} if collection == 'publications' else set())):
                raise ValueError(f"{collection}: unknown research category")
            if record.get("published"):
                required = ("name", "photo", "designation") if collection == "people" else ("title",)
                if collection == "people" and record.get("group") == "leadership" and record.get("photo_pending") is True:
                    required = ("name", "designation")
                if any(not record.get(field) for field in required):
                    raise ValueError(f"{collection}: incomplete published record {key}")
    routes = set()
    for page in data["pages"]:
        route = page["url"]
        if not re.fullmatch(r"/(?:[a-z0-9-]+/)*", route) or route in routes:
            raise ValueError(f"Invalid or duplicate page route: {route}")
        routes.add(route)
        if page.get('category_id') and page['category_id'] not in categories:
            raise ValueError('Page references unknown research category')
    validate_catalog(data, ROOT)
    validate_people(data, ROOT)


def environment(base="", available=()):
    env = Environment(loader=FileSystemLoader(ROOT / "src/templates"),
                      autoescape=select_autoescape(["html"]), undefined=StrictUndefined)
    env.filters["url"] = lambda value: site_url(value, base)
    env.filters['citation'] = citation
    env.filters['doi_url'] = doi_url
    env.tests['contains'] = lambda collection, item: item in collection
    env.globals["available"] = set(available)
    env.globals["seo_metadata"] = metadata
    return env


def build(preview=False, base=""):
    base = normalize_base(base)
    data = load_data()
    validate(data)
    pages = []
    people = {person["id"]: person for person in data["people"]}
    for entry in data["pages"]:
        if not entry.get("published"):
            continue
        page = dict(entry)
        if page.get('category_id'):
            page['category'] = next(c for c in data['categories'] if c['id'] == page['category_id'])
        if page["template"] == "layouts/profile.html":
            person = people.get(page.get("person_id"))
            if not person or not person.get("published"):
                continue
            page["person"] = person
        pages.append(page)
    pages.extend(profile_pages(data))
    env = environment(base, [p["url"] for p in pages])
    # Compile every layout, including those awaiting real page content.
    for name in env.list_templates():
        env.get_template(name)
    output = ROOT / ("_preview" if preview else "_site")
    if output.exists():
        shutil.rmtree(output)
    target = output / base.lstrip("/") if preview else output
    target.mkdir(parents=True)
    shutil.copytree(ROOT / "src/assets", target / "assets")
    (target / ".nojekyll").touch()
    for page in pages:
        destination = target / page["url"].strip("/") / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(env.get_template(page["template"]).render(**data, page=page, seo=metadata(page, data), is_preview=preview))
    if preview:
        page = {"title": "Foundation preview", "url": "/", "description": "Local design-system review only."}
        (target / "index.html").write_text(env.get_template("preview.html").render(**data, page=page, seo=metadata(page, data), is_preview=preview))
    discovery_files(target, pages, preview)
    if not preview:
        for name in ('inequality.csv', 'inequality.svg', 'temperature.csv', 'temperature.svg'):
            (target / 'assets/data' / name).unlink(missing_ok=True)
    print(f"Built {len(pages)} public pages; preview={preview}; base={base or '/'}; output={output.name}")
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--base-path", default="")
    args = parser.parse_args()
    build(args.preview, args.base_path)
