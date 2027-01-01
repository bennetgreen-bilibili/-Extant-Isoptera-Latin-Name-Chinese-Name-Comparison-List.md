# frozen_string_literal: true
# ruby _tools/test_hreflang.rb — render the language links without a site build.
require 'date'
require 'liquid'
require 'yaml'

ROOT = File.expand_path('..', __dir__)
SITE = YAML.safe_load(File.read("#{ROOT}/_config.yml", encoding: 'UTF-8'), permitted_classes: [Date])
BASE = SITE.fetch('base_url')
PREFIXES = SITE.fetch('langs').to_h { |lang| [lang.fetch('code'), lang.fetch('prefix')] }
TRANSLATED = SITE.fetch('langs').select { |lang| lang['taxon_translated'] }.map { |lang| lang['code'] }
raise 'Missing default taxon language' unless TRANSLATED.include?('zh-CN')

robots = File.read("#{ROOT}/robots.txt", encoding: 'UTF-8').split(/^---\s*$/, 3).last
directives = Liquid::Template.parse(robots, error_mode: :strict).render!('site' => SITE)
files = %w[sitemap.xml sitemap.txt sitemap-core.xml sitemap-pages.xml sitemap-taxonomy.xml]
TRANSLATED.each do |code|
  slug = PREFIXES.fetch(code).delete_prefix('/')
  files << "sitemap-species-#{slug.empty? ? 'zh' : slug}.xml"
end
maps = directives.lines.grep(/^Sitemap:/).map { |line| line.delete_prefix('Sitemap: ').strip }
raise "Wrong sitemap declarations in robots.txt: #{maps}" unless maps.sort == files.map { |f| "#{BASE}/#{f}" }.sort

# Inline the Jekyll include that computes path_no_lang. Other includes do not build language links.
layout = File.read("#{ROOT}/_layouts/default.html", encoding: 'UTF-8')
lang_path = File.read("#{ROOT}/_includes/lang-path.html", encoding: 'UTF-8')
layout = layout.gsub(/{%-?\s*include\s+([^\s}]+).*?%}/) { $1 == 'lang-path.html' ? lang_path : '' }
TEMPLATE = Liquid::Template.parse(layout, error_mode: :strict)

def check_links(code, path, targets, extra = {})
  url = PREFIXES.fetch(code) + path
  page = { 'lang' => code, 'url' => url }.merge(extra)
  html = TEMPLATE.render!('site' => SITE, 'page' => page, 'content' => '')
  links = html.scan(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"/)
  expected = targets.map { |lang| [lang, BASE + PREFIXES.fetch(lang) + path] }
  expected << ['x-default', BASE + path] unless targets.empty?
  raise "#{url}: hreflang mismatch #{links.inspect}" unless links.sort == expected.sort

  menu = html.scan(/<a class="lang-dropdown-item" href="([^"]+)" hreflang="([^"]+)"/)
  expected_menu = PREFIXES.filter_map do |lang, prefix|
    next if lang == code || page['lang_only']
    [BASE + prefix + (block_given? ? yield(lang) : path), lang]
  end
  raise "#{url}: language menu mismatch #{menu.inspect}" unless menu.sort == expected_menu.sort
end

PREFIXES.each_key do |code|
  %w[/ /papers/ /changelog/ /list/name-issues/ /basics/colony/].each do |path|
    check_links(code, path, PREFIXES.keys)
  end
  %w[/family/rhinotermitidae/ /subfamily/macrotermitinae/ /genus/enetotermes/ /species/coptotermes-formosanus/].each do |path|
    if TRANSLATED.include?(code)
      check_links(code, path, TRANSLATED)
      check_links(code, path + 'photos/', TRANSLATED, 'photo_kind' => path.split('/')[1], 'back_url' => path) do |lang|
        TRANSLATED.include?(lang) ? path + 'photos/' : path
      end
    else
      check_links(code, path, [], 'hreflang_skip' => true, 'sitemap' => false)
    end
  end
end

%w[en es].each do |code|
  check_links(code, '/list/sections/', [], 'hreflang_skip' => true, 'lang_fallback_zh' => '/list/') do |lang|
    %w[en es].include?(lang) ? '/list/sections/' : '/list/'
  end
end
check_links('zh-CN', '/', [], 'lang_only' => true)
# Older records without the flag may assume translation only for the source language.
SITE['langs'].each { |lang| lang.delete('taxon_translated') if lang['code'] == 'zh-CN' || !lang['taxon_translated'] }
check_links('zh-CN', '/genus/enetotermes/', TRANSLATED)
puts "Language links OK (#{PREFIXES.size} languages, #{TRANSLATED.size} translated taxon editions)"
