"""Compare HTML from full, filtered and incremental inputs using local Jekyll."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

if __package__:
    from . import make_lang_sources as slices
else:
    import make_lang_sources as slices
from langs import LANGUAGES


# Only read and render the fixtures. Never write a site or load project plugins.
RENDER = r"""
begin
  require 'jekyll'
rescue LoadError => e
  warn e.message
  exit 77
end

def render(dir)
  config = Jekyll.configuration('source' => File.expand_path(dir),
    'destination' => File.expand_path('unused', dir), 'safe' => true,
    'plugins' => [], 'quiet' => true, 'disable_disk_cache' => true)
  site = Jekyll::Site.new(config)
  site.read
  site.render
  (site.pages + site.documents).to_h { |p| [p.url, p.output] }
end

ARGV.each do |lang|
  full = render("full/#{lang}")
  light = render("light/#{lang}")
  part = render("selected/#{lang}")
  prefix = lang == 'zh' ? '' : "/#{lang}"
  species = "#{prefix}/species/g-a/"
  download = "#{prefix}/download/"
  raise "Full input mismatch for #{lang}" unless full == light && full.key?("#{prefix}/")
  raise "Selected input mismatch for #{lang}" unless part.size == 2 && part == full.slice(species, download)
  raise "Missing downloads for #{lang}" unless part.fetch(download).include?('fixture.zip')
  fauna = %w[en es].include?(lang) ? lang : 'zh'
  ["soldier-#{fauna}", "distribution-#{lang}", 'species-gbt'].each do |needle|
    raise "Missing #{needle} for #{lang}" unless part.fetch(species).include?(needle)
  end
end
"""


def fixture(root):
    def write(name, text):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    for directory in ("_layouts", "_includes"):
        shutil.copytree(slices.REPO / directory, root / directory)
    (root / "_data").mkdir()
    for file in ("_config.yml", "_data/i18n.yml"):
        shutil.copyfile(slices.REPO / file, root / file)
    write("assets/site.js", "// fixture")
    write("downloads/fixture.zip", "fixture")
    write("_data/fauna_species/g/g-a.json", '{"soldier":"soldier-zh"}')
    selected = {}
    for lang, config in LANGUAGES.items():
        prefix = (config["prefix"] + "/").lstrip("/")
        if prefix:
            write(f"_data/translations_{lang}/fauna_species/g/g-a.json",
                  json.dumps({"soldier": f"soldier-{lang}"}))
            write(f"_data/distribution_{lang}.json", json.dumps({"g-a": f"distribution-{lang}"}))
        write(prefix + "index.md", f"---\npermalink: /{prefix}\n---\nUnselected")
        species = (prefix + "species/" if prefix else "_species/") + "g-a.md"
        write(species, f"""---
layout: species
species_page: true
lang: {config['code']}
permalink: /{prefix}species/g-a/
slug: g-a
genus_id: g
latin: G a
distribution_zh: distribution-zh
distribution_en: distribution-en
---
Fixture""")
        download = prefix + "download.md"
        shutil.copyfile(slices.REPO / download, root / download)
        selected[lang] = [species, download]
    return selected


class SliceRenderTest(unittest.TestCase):
    @unittest.skipUnless(shutil.which("ruby"), "Ruby not installed")
    def test_html_equivalence(self):
        tmp = slices.REPO / "_tmp"
        tmp.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=tmp, prefix="slice-html-") as folder:
            root = Path(folder)
            selected = fixture(root / "source")
            for mode in ("full", "light", "selected"):
                with patch.multiple(slices, REPO=root / "source", OUT=root / mode), redirect_stdout(StringIO()):
                    if mode == "selected":
                        for lang, paths in selected.items():
                            slices.build_selected(lang, paths)
                    else:
                        self.assertEqual(slices.build(full_inputs=mode == "full"), 0)
            run = subprocess.run(["ruby", "-EUTF-8", "-", *selected], cwd=root,
                                 input=RENDER, capture_output=True, encoding="utf-8")
            if run.returncode == 77:
                self.skipTest("Jekyll unavailable: " + run.stderr.strip())
            self.assertEqual(run.returncode, 0, run.stderr + run.stdout)


if __name__ == "__main__":
    unittest.main()
