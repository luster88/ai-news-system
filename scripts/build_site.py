import json
from pathlib import Path
from datetime import datetime, timezone
import html
import re

import markdown
import yaml
from bs4 import BeautifulSoup

from scripts.metrics import check_health
from scripts.model_status import MODEL_STATUS_FILE, find_model_row

def _sanitize_dirname(name: str) -> str:
    """ディレクトリ名に使えない文字を除去する（パストラバーサル防止）。"""
    return re.sub(r'[/\\\.\x00]', '_', name).strip('_') or 'unknown'


from scripts.config import get as cfg, MODEL, CLAUDE_MODEL

BASE_DIR = Path(__file__).resolve().parent.parent
NEWS_DIR = BASE_DIR / "news"
SITE_DIR = BASE_DIR / "_site"
CLAUDE_DIR = BASE_DIR / "claude"

SITE_TITLE = cfg("site_title", "AI News Daily")
PAGE_SIZE = cfg("page_size", 30)  # インデックス1ページあたりの件数
SITE_BASE_URL = cfg("site_base_url", "").rstrip("/")


CSS = """
/* ===== Linear-style Design System (Refined) ===== */
:root{
  --bg:#1a1a27;
  --surface:#14141f;
  --surface-hover:#22222f;
  --surface-active:#2b2b38;
  --text-primary:#e4e4ea;
  --text-secondary:#9a9ab0;
  --text-tertiary:#72728a;
  --text-heading:#ffffff;
  --border:rgba(255,255,255,.08);
  --accent:#7b8fff;
  --accent-hover:#9aa9ff;
  --accent-dim:rgba(123,143,255,.18);
  --font-sans:"Inter",-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;
  --font-mono:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
}

*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{
  font-family:var(--font-sans);
  background:var(--bg);
  color:var(--text-primary);
  line-height:1.5;
  font-size:14px;
  -webkit-font-smoothing:antialiased;
  -moz-osx-font-smoothing:grayscale;
  text-rendering:optimizeLegibility;
}
a{color:var(--text-primary);text-decoration:none}
a:hover{color:var(--accent-hover)}
code,pre{font-family:var(--font-mono)}

/* --- App Shell --- */
.app{display:flex;flex-direction:column;height:100vh}
.topbar{
  display:flex;align-items:center;gap:16px;
  padding:0 20px;height:44px;min-height:44px;
  background:var(--surface);
  border-bottom:1px solid var(--border);
  position:sticky;top:0;z-index:50;
}
.topbar-brand{font-weight:600;font-size:14px;white-space:nowrap}
.topbar-brand a{color:var(--text-heading)}
.topbar-nav{display:flex;align-items:center;gap:2px;margin-left:8px}
.topbar-nav a{
  padding:4px 10px;border-radius:4px;
  font-size:13px;color:var(--text-secondary);
  transition:background .12s,color .12s;
}
.topbar-nav a:hover{background:var(--surface-hover);color:var(--text-heading)}
.topbar-nav a.active{background:var(--accent-dim);color:var(--accent)}
.topbar-search{
  margin-left:auto;
  position:relative;
}
.topbar-search input{
  width:200px;
  background:var(--surface);
  border:1px solid var(--border);
  border-radius:6px;
  color:var(--text-primary);
  padding:5px 10px 5px 28px;
  font-size:13px;outline:none;
  transition:border-color .15s,width .2s;
}
.topbar-search input:focus{border-color:var(--accent);width:280px}
.topbar-search input::placeholder{color:var(--text-tertiary)}
.topbar-search::before{
  content:"⌘K";position:absolute;right:8px;top:50%;transform:translateY(-50%);
  font-size:11px;color:var(--text-tertiary);pointer-events:none;
}
/* Mobile menu toggle */
.mobile-menu-btn{
  display:none;width:32px;height:32px;
  align-items:center;justify-content:center;
  background:none;border:none;color:var(--text-secondary);
  font-size:18px;cursor:pointer;border-radius:4px;
  transition:background .12s;
}
.mobile-menu-btn:hover{background:var(--surface-hover)}

/* --- 3-Column Layout --- */
.layout{display:flex;flex:1;overflow:hidden}
.sidebar-left{
  width:200px;min-width:200px;
  background:var(--surface);
  border-right:1px solid var(--border);
  overflow-y:auto;
  padding:12px 0;
}
.content-area{flex:1;overflow-y:auto;padding:0}
.content-area>.content-header,
.content-area>.list-view,
.content-area>.pagination,
.content-area>.cat-grid{max-width:860px;margin-left:auto;margin-right:auto}
.content-area>div[style]{max-width:860px;margin-left:auto;margin-right:auto}
.sidebar-right{
  width:220px;min-width:220px;
  background:var(--surface);
  border-left:1px solid var(--border);
  overflow-y:auto;
  padding:16px;
}

/* --- Responsive --- */
@media(max-width:1200px){.sidebar-right{display:none}}
@media(max-width:800px){
  .sidebar-left{
    display:none;position:fixed;left:0;top:44px;bottom:0;z-index:40;
    width:260px;
  }
  .sidebar-left.open{display:block}
  .mobile-menu-btn{display:flex}
  .topbar-nav a{padding:4px 8px;font-size:12px}
  .topbar-search{display:none}
  .topbar{padding:0 12px;gap:8px}
  .content-header{padding:12px 16px 0 !important}
  .list-row{padding:12px 16px 14px !important}
  .date-group-heading{padding:10px 16px 4px !important}
  .month-tabs{margin-top:8px}
  .month-tab{padding:5px 10px;font-size:11px}
  .article-detail{padding:20px 16px !important}
  .footer{padding:10px 16px}
}

/* --- Sidebar Navigation --- */
.side-section{padding:0 10px;margin-bottom:16px}
.side-heading{
  font-size:10px;font-weight:600;text-transform:uppercase;
  letter-spacing:.6px;color:var(--text-tertiary);
  padding:8px 8px 6px;
}
.side-link{
  display:flex;align-items:center;gap:6px;
  padding:4px 8px;border-radius:4px;
  font-size:12px;color:var(--text-secondary);
  transition:background .12s,color .12s;
  cursor:pointer;
}
.side-link:hover{background:var(--surface-hover);color:var(--text-heading)}
.side-link.active{background:var(--accent-dim);color:var(--accent)}
.side-count{
  margin-left:auto;font-size:10px;color:var(--text-tertiary);
}
/* --- Sidebar Tree (year/month collapsible) --- */
.side-tree{padding:0 10px;margin-bottom:16px}
.side-tree details{margin:0}
.side-tree summary{
  list-style:none;cursor:pointer;
  display:flex;align-items:center;gap:4px;
  padding:3px 8px;border-radius:4px;
  transition:background .12s;
  user-select:none;
}
.side-tree summary::-webkit-details-marker{display:none}
.side-tree summary:hover{background:var(--surface-hover)}
.side-tree summary::before{
  content:"▸";font-size:9px;color:var(--text-tertiary);
  width:10px;text-align:center;flex-shrink:0;
  transition:transform .15s;
}
.side-tree details[open]>summary::before{transform:rotate(90deg)}
.side-tree .tree-year>summary{
  font-size:11px;font-weight:600;color:var(--text-tertiary);
  padding:6px 8px 4px;
  letter-spacing:.3px;
}
.side-tree .tree-month>summary{
  font-size:11px;font-weight:500;color:var(--text-secondary);
  padding:3px 8px 3px 18px;
}
.side-tree .tree-month .side-link{
  padding-left:28px;font-size:11px;
}
.side-tree .tree-month .side-count{font-size:9px}

/* --- Content Header --- */
.content-header{
  padding:16px 28px 0;
  border-bottom:1px solid var(--border);
}
.content-title{font-size:15px;font-weight:600;color:var(--text-heading)}
.content-subtitle{font-size:12px;color:var(--text-tertiary);margin-top:2px}
/* Month tabs */
.month-tabs{
  display:flex;gap:0;margin-top:10px;overflow-x:auto;
  -webkit-overflow-scrolling:touch;
}
.month-tab{
  padding:6px 14px;font-size:12px;
  color:var(--text-tertiary);white-space:nowrap;
  border-bottom:2px solid transparent;
  transition:color .12s,border-color .12s;
  cursor:pointer;text-decoration:none;
}
.month-tab:hover{color:var(--text-primary)}
.month-tab.active{
  color:var(--accent);
  border-bottom-color:var(--accent);
}

/* --- List Items --- */
.list-view{padding:0}
.list-row{
  display:block;
  padding:14px 28px 16px;
  border-bottom:1px solid var(--border);
  transition:background .15s;
  cursor:pointer;
  text-decoration:none;
  color:inherit;
}
.list-row:hover{background:var(--surface-hover)}
.list-row:active{background:var(--surface-active)}
.list-row:first-child{border-top:none}
/* 最新の記事を少しだけ強調 */
.list-row:first-child .list-row-title{color:var(--text-heading)}
.list-row:first-child .list-row-title::before{
  content:"";display:inline-block;width:6px;height:6px;
  background:var(--accent);border-radius:50%;
  margin-right:8px;vertical-align:middle;
  position:relative;top:-1px;
}
.list-row-body{min-width:0}
.list-row-title{
  font-size:15px;font-weight:600;
  color:var(--text-primary);
  line-height:1.45;
  margin-bottom:4px;
}
.list-row-summary{
  font-size:13px;color:var(--text-secondary);
  line-height:1.55;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;
}
.list-row-meta{
  display:flex;align-items:center;gap:8px;
  margin-top:8px;
}
.meta-date{
  font-size:11px;color:var(--text-tertiary);white-space:nowrap;
}
.meta-count{
  font-size:11px;color:var(--text-tertiary);white-space:nowrap;
}
.meta-count::after{content:" items"}

/* --- Tags --- */
.tag{
  display:inline-block;
  background:#2a2a3e;
  color:#a0a0c0;
  padding:1px 6px;border-radius:3px;
  font-size:11px;line-height:1.5;
  text-decoration:none;
  transition:color .12s,background .12s;
}
.tag:hover{color:var(--text-primary);background:#353550}
.tag+.tag{margin-left:4px}
.tag-row{display:inline-flex;flex-wrap:wrap;align-items:center;margin-left:4px}

/* --- Date Group --- */
.date-group-heading{
  font-size:11px;font-weight:600;text-transform:uppercase;
  letter-spacing:.3px;color:var(--text-tertiary);
  padding:12px 28px 6px;
  background:var(--bg);
  position:sticky;top:0;z-index:5;
}

/* --- Pagination --- */
.pagination{
  display:flex;align-items:center;justify-content:center;gap:4px;
  padding:16px 24px;border-top:1px solid var(--border);
}
.pagination a,.pagination span{
  display:inline-flex;align-items:center;justify-content:center;
  min-width:32px;height:28px;
  border-radius:4px;padding:0 8px;font-size:13px;
  color:var(--text-secondary);
  transition:background .12s;
}
.pagination a:hover{background:var(--surface-hover);color:var(--text-heading)}
.pagination .current{background:var(--accent-dim);color:var(--accent);font-weight:600}

/* --- Sidebar Right Sections --- */
.sidebar-section{margin-bottom:20px}
.sidebar-section-title{
  font-size:10px;font-weight:600;text-transform:uppercase;
  letter-spacing:.6px;color:var(--text-tertiary);
  margin-bottom:8px;
}
.sidebar-tag-cloud{display:flex;flex-wrap:wrap;gap:5px}
.sidebar-link{
  display:block;padding:3px 0;
  font-size:12px;color:var(--text-secondary);
  transition:color .12s;
}
.sidebar-link:hover{color:var(--text-heading)}

/* --- Footer --- */
.footer{
  padding:12px 24px;
  font-size:12px;color:var(--text-tertiary);
  border-top:1px solid var(--border);
  background:var(--surface);
}

/* --- Article Detail --- */
.article-detail{
  max-width:800px;margin:0 auto;
  padding:32px 40px;
}
.back-link{
  display:inline-flex;align-items:center;gap:4px;
  font-size:13px;color:var(--text-secondary);margin-bottom:20px;
}
.back-link:hover{color:var(--accent)}
.article-detail-header{margin-bottom:24px;padding-bottom:16px;border-bottom:1px solid var(--border)}
.article-detail-title{font-size:32px;font-weight:700;line-height:1.22;letter-spacing:-.02em;color:var(--text-heading)}
.article-detail-meta{font-size:13px;color:var(--text-tertiary);margin-top:10px}
.article-body h1,.article-body h2,.article-body h3{margin-top:1.8em;margin-bottom:.4em;color:var(--text-heading)}
.article-body h1{font-size:24px;font-weight:700;line-height:1.25;letter-spacing:-.015em}
.article-body h2{font-size:22px;font-weight:600;line-height:1.3;letter-spacing:-.01em;padding-bottom:.3em;border-bottom:1px solid var(--border)}
.article-body h3{font-size:20px;font-weight:600;line-height:1.35;letter-spacing:-.01em}
.article-body p,.article-body li{color:var(--text-primary);font-size:15px;line-height:1.9;margin-bottom:.3em}
.article-body p+p{margin-top:.8em}
.article-body ul,.article-body ol{padding-left:1.4em;margin:.4em 0}
.article-body hr{border:none;border-top:1px solid var(--border);margin:24px 0}
@media(max-width:860px){.article-detail{padding:24px 20px}}
.article-body pre{
  overflow:auto;border-radius:6px;padding:14px;
  background:var(--surface);border:1px solid var(--border);
  font-size:13px;
}
.article-body code{background:#2a2a3e;padding:.15em .35em;border-radius:3px;font-size:13px}
.article-body pre code{background:transparent;padding:0}
.article-body a{color:var(--accent)}
.article-body a:hover{color:var(--accent-hover);text-decoration:underline}

/* --- Tables --- */
.article-body table{
  width:100%;max-width:100%;border-collapse:collapse;
  margin:16px 0 24px;font-size:13px;line-height:1.6;
  display:block;overflow-x:auto;-webkit-overflow-scrolling:touch;
}
.article-body th,.article-body td{
  padding:8px 12px;border-bottom:1px solid var(--border);
  text-align:left;vertical-align:top;
}
.article-body th{
  color:var(--text-secondary);font-weight:600;font-size:11px;
  text-transform:uppercase;letter-spacing:.3px;
}
.article-body tr:hover td{background:var(--surface-hover)}
.tbl-ranking td:nth-child(1){width:40px;text-align:center;white-space:nowrap}
.tbl-ranking td:nth-child(2){min-width:140px}
.tbl-ranking td:nth-child(3){white-space:nowrap}
.tbl-ranking td:nth-child(4){text-align:right;white-space:nowrap}
.tbl-ranking td:nth-child(5){min-width:160px}
.tbl-pricing td:nth-child(1){min-width:120px}
.tbl-pricing td:nth-child(2){white-space:nowrap}
.tbl-pricing td:nth-child(3){text-align:right;white-space:nowrap}
.tbl-pricing td:nth-child(4){text-align:right;white-space:nowrap}
.tbl-pricing td:nth-child(5){text-align:center;white-space:nowrap}
.tbl-category td:nth-child(1){min-width:120px}
.tbl-category td:nth-child(2){white-space:nowrap}
.tbl-category td:nth-child(3){text-align:center;white-space:nowrap}
.tbl-category td:nth-child(4){min-width:180px}

/* --- Search --- */
#search-results .list-row{display:none}
#search-results .list-row.match{display:flex}
#no-results{display:none;color:var(--text-secondary);padding:20px 24px}
.search-input-full{
  width:100%;background:var(--surface);
  border:1px solid var(--border);border-radius:6px;
  color:var(--text-primary);padding:10px 14px;font-size:14px;outline:none;
  margin-bottom:0;
}
.search-input-full:focus{border-color:var(--accent)}

/* --- Health Banner --- */
.health-banner{
  background:rgba(255,180,50,.08);border-bottom:1px solid rgba(255,180,50,.15);
  padding:8px 24px;font-size:13px;color:var(--text-secondary);
}
.health-banner strong{color:rgba(255,180,50,.9)}

/* --- Category Cards (for Claude pages) --- */
.cat-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1px;background:var(--border)}
.cat-card{
  padding:12px 16px;background:var(--bg);
  transition:background .12s;
}
.cat-card:hover{background:var(--surface-hover)}
.cat-card-name{font-size:14px;font-weight:500;color:var(--text-heading)}
.cat-card-desc{font-size:12px;color:var(--text-secondary);margin-top:2px}
.cat-card-link{font-size:12px;color:var(--accent);margin-top:4px;display:inline-block}

/* --- Empty State --- */
.empty-state{padding:40px 24px;text-align:center;color:var(--text-tertiary);font-size:14px}

/* --- Favorites --- */
.fav-tag{
  display:inline-block;
  background:#2a2a3e;
  color:var(--accent);
  padding:1px 8px;border-radius:10px;
  font-size:11px;line-height:1.6;
  text-decoration:none;
  transition:background .12s;
}
.fav-tag:hover{background:#353550}
.fav-tag+.fav-tag{margin-left:4px}
.fav-memo{font-size:12px;color:var(--text-tertiary);margin-top:2px;font-style:italic}

/* --- Dashboard --- */
.dash-cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin-bottom:24px}
.dash-card{background:var(--surface);border:1px solid var(--border);border-radius:6px;padding:14px 16px}
.dash-card-label{font-size:11px;color:var(--text-tertiary);text-transform:uppercase;letter-spacing:.5px;margin-bottom:4px}
.dash-card-value{font-size:22px;font-weight:600;color:var(--text-heading)}
.dash-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.dash-chart-box{background:var(--surface);border:1px solid var(--border);border-radius:6px;padding:16px}
.dash-chart-wide{grid-column:span 2}
.dash-chart-title{font-size:13px;font-weight:600;color:var(--text-secondary);margin:0 0 12px}
@media(max-width:800px){
  .dash-grid{grid-template-columns:1fr}
  .dash-chart-wide{grid-column:span 1}
  .dash-cards{grid-template-columns:repeat(2,1fr)}
}
.fav-source{
  display:inline-block;font-size:11px;
  color:var(--text-tertiary);margin-left:8px;
}

/* --- Article Day Navigation --- */
.day-nav{
  display:flex;justify-content:space-between;align-items:center;
  padding:16px 0;margin-top:24px;
  border-top:1px solid var(--border);
}
.day-nav a{
  display:inline-flex;align-items:center;gap:4px;
  font-size:13px;color:var(--text-secondary);
  padding:6px 12px;border-radius:4px;
  transition:background .12s,color .12s;
}
.day-nav a:hover{background:var(--surface-hover);color:var(--accent-hover)}
.day-nav .nav-placeholder{width:120px}

/* --- Section Filter --- */
.section-filter-bar{
  display:flex;flex-wrap:wrap;gap:6px;
  padding:12px 0;margin-bottom:8px;
  border-bottom:1px solid var(--border);
}
.section-filter-btn{
  padding:4px 12px;border-radius:4px;
  font-size:12px;font-weight:500;font-family:inherit;
  color:var(--text-secondary);
  background:var(--surface);
  border:1px solid var(--border);
  cursor:pointer;
  transition:background .12s,color .12s,border-color .12s;
}
.section-filter-btn:hover{
  background:var(--surface-hover);color:var(--text-primary);
}
.section-filter-btn.active{
  background:var(--accent-dim);color:var(--accent);
  border-color:var(--accent);
}
.article-section.section-hidden{display:none}

/* --- Utility --- */
.visually-hidden{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}
"""

SEARCH_JS = """
(function(){
  const input = document.getElementById('search-input');
  if(!input) return;

  let index = null;

  async function loadIndex(){
    try{
      const r = await fetch(ROOT_PATH + '/search-index.json');
      index = await r.json();
    } catch(e){ index = []; }
  }

  function renderResults(q){
    const container = document.getElementById('search-page-results');
    const noResult  = document.getElementById('no-results');
    if(!container) return;

    container.innerHTML = '';
    if(!q || q.length < 2){ noResult.style.display='none'; return; }

    const words = q.toLowerCase().split(/\\s+/).filter(Boolean);
    const hits = (index||[]).filter(item=>{
      const text = (item.title + ' ' + item.summary).toLowerCase();
      return words.every(w => text.includes(w));
    });

    if(hits.length === 0){
      noResult.style.display = 'block';
      return;
    }
    noResult.style.display = 'none';

    hits.slice(0,50).forEach(item=>{
      const a = document.createElement('a');
      a.className = 'list-row';
      a.href = ROOT_PATH + '/' + item.url;
      a.innerHTML =
        '<div class="list-row-body">' +
        '<div class="list-row-title">' + escHtml(item.title) + '</div>' +
        '<div class="list-row-summary">' + escHtml((item.summary||'').slice(0,120)) + '</div>' +
        '</div>' +
        '<div class="list-row-meta"><span class="meta-date">' + escHtml(item.date) + '</span></div>';
      container.appendChild(a);
    });
  }

  function escHtml(s){
    return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
  }

  loadIndex().then(()=>{
    const q = new URLSearchParams(location.search).get('q') || '';
    if(q){ input.value = q; renderResults(q); }
  });

  input.addEventListener('input', ()=>{ renderResults(input.value.trim()); });

  // ヘッダーのサーチボックスからページ遷移
  const headerInput = document.getElementById('header-search');
  if(headerInput){
    headerInput.addEventListener('keydown', e=>{
      if(e.key==='Enter' && headerInput.value.trim()){
        location.href = ROOT_PATH + '/search/index.html?q=' + encodeURIComponent(headerInput.value.trim());
      }
    });
  }
})();
"""

SECTION_FILTER_JS = """
(function(){
  var bar = document.querySelector('.section-filter-bar');
  if(!bar) return;

  var btns = bar.querySelectorAll('.section-filter-btn');
  var sections = document.querySelectorAll('.article-section');

  btns.forEach(function(btn){
    btn.addEventListener('click', function(){
      var target = this.getAttribute('data-section');

      btns.forEach(function(b){ b.classList.remove('active'); });
      this.classList.add('active');

      sections.forEach(function(sec){
        if(target === 'all'){
          sec.classList.remove('section-hidden');
        } else {
          if(sec.getAttribute('data-section') === target){
            sec.classList.remove('section-hidden');
          } else {
            sec.classList.add('section-hidden');
          }
        }
      });
    });
  });
})();
"""

MD_EXTENSIONS = [
    "fenced_code",
    "tables",
    "toc",
    "sane_lists",
]


def _safe_url(url: str) -> str:
    """http / https / mailto と相対 URL 以外は "#" を返す。"""
    # ブラウザと同じく、文字参照を展開し空白・制御文字を除いてからスキームを見る
    scheme = re.match(r"[^/?#:]*:", re.sub(r"[\x00-\x20]", "", html.unescape(url)))
    if scheme and scheme.group().lower() not in ("http:", "https:", "mailto:"):
        return "#"
    return url


class _SafeUrlTreeprocessor(markdown.treeprocessors.Treeprocessor):
    """http / https / mailto と相対 URL 以外の href・src を "#" に置き換える。"""

    def run(self, root):
        for el in root.iter():
            for attr in ("href", "src"):
                url = el.get(attr)
                if url is None:
                    continue
                if _safe_url(url.replace(markdown.util.AMP_SUBSTITUTE, "&")) == "#":
                    el.set(attr, "#")


def _md_to_html(text: str) -> str:
    """Markdown を HTML に変換する。本文は外部の RSS や Web ページ由来なので、
    生の HTML はタグとして通さず文字として表示し、危険なスキームのリンクは無効化する。"""
    md = markdown.Markdown(extensions=MD_EXTENSIONS)
    md.preprocessors.deregister("html_block")
    md.inlinePatterns.deregister("html")
    md.treeprocessors.register(_SafeUrlTreeprocessor(md), "safe_url", 1)
    return md.convert(text)


def strip_front_matter(text: str) -> tuple[dict, str]:
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}, text

    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        return {}, text

    raw_meta, body = parts
    raw_meta = raw_meta.replace("---\n", "", 1)
    meta = {}

    for line in raw_meta.splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()

    return meta, body


def _parse_tags_from_meta(meta: dict) -> list[str]:
    """フロントマターの tags フィールドをパースして文字列リストで返す。"""
    raw = meta.get("tags", "")
    if not raw:
        return []
    # "[LLM, Agent, 画像生成]" 形式
    raw = raw.strip().strip("[]")
    return [t.strip() for t in raw.split(",") if t.strip()]


def extract_summary_bullets(md_body: str, max_lines: int = 2) -> list[str]:
    lines = md_body.splitlines()
    bullets = []
    in_summary = False

    for line in lines:
        stripped = line.strip()

        if stripped == "## 今日の総括":
            in_summary = True
            continue

        if in_summary and stripped.startswith("## "):
            break

        if in_summary and stripped.startswith("- "):
            bullets.append(stripped[2:].strip())

        if len(bullets) >= max_lines:
            break

    return bullets


def article_title_from_body(md_body: str, fallback: str) -> str:
    for line in md_body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def read_news_files() -> list[Path]:
    """通常の日報ファイル（prev- / test- を除く）を返す。"""
    return sorted(
        (f for f in NEWS_DIR.glob("*/*/*.md")
         if not f.name.startswith("prev-") and not f.name.startswith("test-")),
        reverse=True,
    )


def read_prev_files() -> list[Path]:
    """prev- プレフィックス付きの保存用ファイルを返す。"""
    return sorted(NEWS_DIR.glob("*/*/*prev-*.md"), reverse=True)


def read_test_files() -> list[Path]:
    """test- プレフィックス付きのテスト出力ファイルを返す。"""
    return sorted(
        (f for f in NEWS_DIR.glob("*/*/*.md") if f.name.startswith("test-")),
        reverse=True,
    )


def page_shell(title: str, body_html: str, root_rel: str = ".") -> str:
    root_rel = root_rel.rstrip("/")
    return f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{html.escape(title)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&family=Noto+Sans+JP:wght@400;500;600;700&display=swap">
  <link rel="stylesheet" href="{root_rel}/style.css">
  <link rel="alternate" type="application/atom+xml" title="{html.escape(SITE_TITLE)}" href="{root_rel}/feed.xml">
</head>
<body class="app">
  <header class="topbar">
    <button class="mobile-menu-btn" id="menu-toggle" aria-label="Menu">☰</button>
    <div class="topbar-brand"><a href="{root_rel}/index.html">{SITE_TITLE}</a></div>
    <nav class="topbar-nav">
      <a href="{root_rel}/index.html">AI News</a>
      <a href="{root_rel}/weekly/index.html">Weekly</a>
      <a href="{root_rel}/claude/index.html">Claude</a>
      <a href="{root_rel}/models/index.html">Models</a>
      <a href="{root_rel}/tags/index.html">Tags</a>
      <a href="{root_rel}/topics/index.html">Topics</a>
      <a href="{root_rel}/favorites/index.html">Favorites</a>
      <a href="{root_rel}/dashboard/index.html">Dashboard</a>
      <a href="{root_rel}/search/index.html">Search</a>
    </nav>
    <div class="topbar-search">
      <input id="header-search" type="search" placeholder="Search…" autocomplete="off">
    </div>
  </header>
  {body_html}
  <script>const ROOT_PATH="{root_rel}";</script>
  <script>{SEARCH_JS}</script>
  <script>{SECTION_FILTER_JS}</script>
  <script>
(function(){{
  var btn=document.getElementById('menu-toggle');
  if(!btn)return;
  btn.addEventListener('click',function(){{
    var sb=document.querySelector('.sidebar-left');
    if(sb)sb.classList.toggle('open');
  }});
  document.addEventListener('click',function(e){{
    var sb=document.querySelector('.sidebar-left');
    if(!sb||!sb.classList.contains('open'))return;
    if(!sb.contains(e.target)&&e.target!==btn)sb.classList.remove('open');
  }});
}})();
</script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# インデックスページ（ページネーション対応）
# ---------------------------------------------------------------------------

def _item_html(file: Path, root_rel: str) -> str:
    root_rel = root_rel.rstrip("/")
    rel_parts = file.relative_to(NEWS_DIR).parts
    year, month, filename = rel_parts
    day = filename.replace(".md", "")
    target = f"{root_rel}/news/{year}/{month}/{day}/index.html"

    raw = file.read_text(encoding="utf-8")
    meta, body = strip_front_matter(raw)
    title = article_title_from_body(body, day)
    bullets = extract_summary_bullets(body, max_lines=2)
    preview = " / ".join(html.escape(x) for x in bullets) if bullets else ""
    total_items = meta.get("total_items", "")

    tags = _parse_tags_from_meta(meta)
    tags_html = "".join(
        f'<span class="tag">{html.escape(t)}</span>'
        for t in tags[:4]
    )
    tags_row = f'<span class="tag-row">{tags_html}</span>' if tags_html else ""

    return f"""<a class="list-row" href="{target}">
      <div class="list-row-title">{html.escape(title)}</div>
      <div class="list-row-summary">{preview}</div>
      <div class="list-row-meta">
        <span class="meta-date">{html.escape(day)}</span>
        <span class="meta-count">{html.escape(str(total_items))}</span>
        {tags_row}
      </div>
    </a>"""


def _pagination_html(current_page: int, total_pages: int, root_rel: str) -> str:
    root_rel = root_rel.rstrip("/")
    if total_pages <= 1:
        return ""

    parts = []
    if current_page > 1:
        prev_href = f"{root_rel}/index.html" if current_page == 2 else f"{root_rel}/page/{current_page - 1}/index.html"
        parts.append(f'<a href="{prev_href}">← 前</a>')

    for p in range(1, total_pages + 1):
        if p == current_page:
            parts.append(f'<span class="current">{p}</span>')
        else:
            href = f"{root_rel}/index.html" if p == 1 else f"{root_rel}/page/{p}/index.html"
            parts.append(f'<a href="{href}">{p}</a>')

    if current_page < total_pages:
        next_href = f"{root_rel}/page/{current_page + 1}/index.html"
        parts.append(f'<a href="{next_href}">次 →</a>')

    return f'<nav class="pagination">{"".join(parts)}</nav>'


def _build_health_banner() -> str:
    """メトリクスの健全性チェック結果から HTML バナーを生成する。警告なしなら空文字。"""
    try:
        warnings = check_health()
    except Exception:
        return ""

    if not warnings:
        return ""

    zero_sources = [w for w in warnings if w["type"] == "zero_streak"]
    body_warns = [w for w in warnings if w["type"] == "body_rate_low"]
    drop_warns = [w for w in warnings if w["type"] == "count_drop"]

    details = []
    if zero_sources:
        names = ", ".join(w["source"] for w in zero_sources)
        details.append(f"0件が続くソース {len(zero_sources)}件: {names}")
    if body_warns:
        details.append(body_warns[0]["message"])
    if drop_warns:
        details.append(drop_warns[0]["message"])

    detail_html = " / ".join(html.escape(d) for d in details)

    return f"""<div class="health-banner">
      <strong>収集健全性: 注意（{len(warnings)}件）</strong> — {detail_html}
    </div>"""


def _build_date_tree(files: list[Path], root_rel: str, current_ym: str = "") -> str:
    """年/月/日の折りたたみツリーHTMLを生成する。
    current_ym は 'YYYY/MM' 形式で、該当する年・月をデフォルトopenにする。
    """
    root_rel = root_rel.rstrip("/")
    from collections import OrderedDict
    # ファイルを year -> month -> [day, ...] に分類
    tree: dict[str, dict[str, list[tuple[str, str]]]] = OrderedDict()
    for file in files:
        rel_parts = file.relative_to(NEWS_DIR).parts
        year, month, filename = rel_parts
        day = filename.replace(".md", "")
        target = f"{root_rel}/news/{year}/{month}/{day}/index.html"
        tree.setdefault(year, OrderedDict()).setdefault(month, []).append((day, target))

    if not tree:
        return '<div class="side-section"><div class="side-heading">Daily Reports</div></div>'

    # 現在の年月を特定（current_ym がなければ最新ファイルから）
    if not current_ym and files:
        parts = files[0].relative_to(NEWS_DIR).parts
        current_ym = f"{parts[0]}/{parts[1]}"
    cur_year, cur_month = (current_ym.split("/", 1) + [""])[:2]

    parts_html = []
    for year, months in tree.items():
        year_open = " open" if year == cur_year else ""
        month_parts = []
        year_count = sum(len(days) for days in months.values())
        for month, days in months.items():
            month_open = " open" if year == cur_year and month == cur_month else ""
            day_links = "".join(
                f'<a class="side-link" href="{href}">{html.escape(day)}</a>'
                for day, href in days
            )
            month_parts.append(
                f'<details class="tree-month"{month_open}>'
                f'<summary>{html.escape(month)} <span class="side-count">{len(days)}</span></summary>'
                f'{day_links}</details>'
            )
        parts_html.append(
            f'<details class="tree-year"{year_open}>'
            f'<summary>{html.escape(year)} <span class="side-count">{year_count}</span></summary>'
            f'{"".join(month_parts)}</details>'
        )

    return f'<div class="side-tree"><div class="side-heading">Daily Reports</div>{"".join(parts_html)}</div>'


def _build_month_tabs(files: list[Path], active_month: str, root_rel: str) -> str:
    """月タブHTMLを生成する。active_month は 'YYYY-MM' or 'all'。"""
    root_rel = root_rel.rstrip("/")
    months: list[str] = []
    seen = set()
    for file in files:
        rel_parts = file.relative_to(NEWS_DIR).parts
        ym = f"{rel_parts[0]}-{rel_parts[1]}"
        if ym not in seen:
            seen.add(ym)
            months.append(ym)

    if not months:
        return ""

    tabs = []
    all_active = ' class="month-tab active"' if active_month == "all" else ' class="month-tab"'
    tabs.append(f'<a href="{root_rel}/index.html"{all_active}>All</a>')
    for ym in months:
        active = ' class="month-tab active"' if ym == active_month else ' class="month-tab"'
        tabs.append(f'<a href="{root_rel}/month/{ym}/index.html"{active}>{ym}</a>')

    return f'<div class="month-tabs">{"".join(tabs)}</div>'


def _collect_months(files: list[Path]) -> list[str]:
    """ファイル群からユニークな 'YYYY-MM' リスト (降順) を返す。"""
    seen = []
    s = set()
    for f in files:
        p = f.relative_to(NEWS_DIR).parts
        ym = f"{p[0]}-{p[1]}"
        if ym not in s:
            s.add(ym)
            seen.append(ym)
    return seen


def _section_headings(md_body: str, section: str, limit: int = 3) -> list[str]:
    """「## section」の中にある「### 見出し」を先頭から limit 件返す（「1. 」などの番号は外す）。"""
    m = re.search(rf"^## {re.escape(section)}[ \t]*\n(.*?)(?=^## |\Z)", md_body, flags=re.MULTILINE | re.DOTALL)
    if not m:
        return []
    heads = re.findall(r"^### (?:\d+\.\s+)?(.+)$", m.group(1), flags=re.MULTILINE)
    return [h.strip() for h in heads[:limit]]


def _home_card(title: str, lines: list[str], href: str, link_label: str) -> str:
    items = "".join(f'<div class="cat-card-desc">・{html.escape(l)}</div>' for l in lines)
    return f"""
          <div class="cat-card">
            <div class="cat-card-name">{html.escape(title)}</div>
            {items}
            <a class="cat-card-link" href="{href}">{html.escape(link_label)} →</a>
          </div>"""


def _home_highlights_html(files: list[Path]) -> str:
    """トップページ最上部の入口: 今日の3件 / 今週のまとめ / Claude の最新。材料がないカードは出さない。"""
    cards = []

    if files:
        year, month, filename = files[0].relative_to(NEWS_DIR).parts
        day = filename.replace(".md", "")
        _, body = strip_front_matter(files[0].read_text(encoding="utf-8"))
        top3 = _section_headings(body, "注目3件")
        if top3:
            cards.append(_home_card(f"今日の3件（{day}）", top3, f"news/{year}/{month}/{day}/index.html", "日報を読む"))

    weekly_files = sorted(WEEKLY_MD_DIR.glob("*.md")) if WEEKLY_MD_DIR.exists() else []
    if weekly_files:
        meta, body = strip_front_matter(weekly_files[-1].read_text(encoding="utf-8"))
        highlights = _section_headings(body, "今週のハイライト")
        if highlights:
            period = f"{meta.get('week_start', '')} 〜 {meta.get('week_end', '')}"
            cards.append(_home_card(f"今週のまとめ（{period}）", highlights, "weekly/index.html", "週報を読む"))

    daily = _read_claude_daily_entries(_read_claude_articles())
    if daily:
        day = max(daily)
        titles = [e["title"] for e in daily[day][:3]]
        cards.append(_home_card(f"Claude の最新（{day}・{len(daily[day])}件）", titles, f"claude/daily/{day}/index.html", "Claude 日次を読む"))

    return f'<div class="cat-grid">{"".join(cards)}</div>' if cards else ""


def build_index_pages(files: list[Path], prev_files: list[Path] | None = None, test_files: list[Path] | None = None) -> None:
    total_pages = max(1, (len(files) + PAGE_SIZE - 1) // PAGE_SIZE)

    # 左サイドバー: 年/月ツリー
    date_tree_html = _build_date_tree(files, ".")

    # テスト記事リンク
    test_nav_links = ""
    if test_files:
        links = []
        for file in test_files[:10]:
            rel_parts = file.relative_to(NEWS_DIR).parts
            year, month, filename = rel_parts
            day = filename.replace(".md", "")
            target = f"news/{year}/{month}/{day}/index.html"
            label = day.replace("test-", "")
            links.append(f'<a class="side-link" href="{target}">{html.escape(label)}</a>')
        test_nav_links = f"""
        <div class="side-section">
          <div class="side-heading">Test</div>
          {"".join(links)}
        </div>"""

    # 保存記事リンク
    prev_nav_links = ""
    if prev_files:
        links = []
        for file in prev_files[:10]:
            rel_parts = file.relative_to(NEWS_DIR).parts
            year, month, filename = rel_parts
            day = filename.replace(".md", "")
            target = f"news/{year}/{month}/{day}/index.html"
            label = day.replace("prev-", "")
            links.append(f'<a class="side-link" href="{target}">{html.escape(label)}</a>')
        prev_nav_links = f"""
        <div class="side-section">
          <div class="side-heading">Saved</div>
          {"".join(links)}
        </div>"""

    # 右サイドバー: 全タグ集計
    all_tags: dict[str, int] = {}
    for file in files:
        raw = file.read_text(encoding="utf-8")
        meta, _ = strip_front_matter(raw)
        for t in _parse_tags_from_meta(meta):
            all_tags[t] = all_tags.get(t, 0) + 1
    tag_cloud_html = "".join(
        f'<a href="tags/{html.escape(_sanitize_dirname(t))}/index.html" class="tag">{html.escape(t)} {c}</a>'
        for t, c in sorted(all_tags.items(), key=lambda x: -x[1])
    )

    # 月タブ
    month_tabs = _build_month_tabs(files, "all", ".")

    for page_num in range(1, total_pages + 1):
        start = (page_num - 1) * PAGE_SIZE
        page_files = files[start: start + PAGE_SIZE]

        items_html = [_item_html(f, ".") for f in page_files]

        pagination = _pagination_html(page_num, total_pages, ".")

        health_banner = _build_health_banner() if page_num == 1 else ""
        home_highlights = _home_highlights_html(files) if page_num == 1 else ""

        body_html = f"""
  {health_banner}
  <div class="layout">
    <aside class="sidebar-left">
      {date_tree_html}
      {test_nav_links}
      {prev_nav_links}
    </aside>
    <main class="content-area">
      <div class="content-header">
        <div class="content-title">{"All AI News" if page_num == 1 else f"Page {page_num}"}</div>
        <div class="content-subtitle">{len(files)} daily reports</div>
        {month_tabs}
      </div>
      {home_highlights}
      <div class="list-view">
        {''.join(items_html) if items_html else '<div class="empty-state">No reports yet.</div>'}
      </div>
      {pagination}
    </main>
    <aside class="sidebar-right">
      <div class="sidebar-section">
        <div class="sidebar-section-title">Tags</div>
        <div class="sidebar-tag-cloud">
          {tag_cloud_html if tag_cloud_html else '<span style="color:var(--text-tertiary);font-size:12px">No tags</span>'}
        </div>
      </div>
      <div class="sidebar-section">
        <div class="sidebar-section-title">Links</div>
        <a class="sidebar-link" href="claude/index.html">Claude Info</a>
        <a class="sidebar-link" href="models/index.html">Model Report</a>
        <a class="sidebar-link" href="favorites/index.html">Favorites</a>
        <a class="sidebar-link" href="search/index.html">Search</a>
      </div>
    </aside>
  </div>
  <footer class="footer">Built automatically from daily Markdown files.</footer>"""

        page_title = SITE_TITLE if page_num == 1 else f"{SITE_TITLE} - Page {page_num}"
        html_text = page_shell(page_title, body_html, root_rel=".")

        if page_num == 1:
            (SITE_DIR / "index.html").write_text(html_text, encoding="utf-8")
        else:
            page_dir = SITE_DIR / "page" / str(page_num)
            page_dir.mkdir(parents=True, exist_ok=True)
            (page_dir / "index.html").write_text(html_text, encoding="utf-8")

    # --- 月別ページ生成 ---
    months = _collect_months(files)
    for ym in months:
        y, m = ym.split("-")
        month_files = [f for f in files if f.relative_to(NEWS_DIR).parts[0] == y and f.relative_to(NEWS_DIR).parts[1] == m]
        if not month_files:
            continue

        items_html = [_item_html(f, "../..") for f in month_files]
        month_tabs_html = _build_month_tabs(files, ym, "../..")
        tree_html = _build_date_tree(files, "../..", current_ym=f"{y}/{m}")

        month_body = f"""
  <div class="layout">
    <aside class="sidebar-left">
      {tree_html}
    </aside>
    <main class="content-area">
      <div class="content-header">
        <div class="content-title">{html.escape(ym)}</div>
        <div class="content-subtitle">{len(month_files)} reports</div>
        {month_tabs_html}
      </div>
      <div class="list-view">
        {''.join(items_html)}
      </div>
    </main>
    <aside class="sidebar-right">
      <div class="sidebar-section">
        <div class="sidebar-section-title">Tags</div>
        <div class="sidebar-tag-cloud">
          {tag_cloud_html if tag_cloud_html else '<span style="color:var(--text-tertiary);font-size:12px">No tags</span>'}
        </div>
      </div>
    </aside>
  </div>"""

        month_dir = SITE_DIR / "month" / ym
        month_dir.mkdir(parents=True, exist_ok=True)
        (month_dir / "index.html").write_text(
            page_shell(f"{ym} - {SITE_TITLE}", month_body, root_rel="../.."),
            encoding="utf-8",
        )

    if months:
        print(f"[info] built {len(months)} month page(s): {', '.join(months)}")


# ---------------------------------------------------------------------------
# 記事詳細ページ
# ---------------------------------------------------------------------------

def _day_nav_html(files: list[Path], idx: int) -> str:
    """前日・翌日ナビゲーションHTMLを返す。files は降順（新しい順）。"""
    # files は降順なので idx-1 が翌日、idx+1 が前日
    prev_link = ""
    next_link = ""

    if idx + 1 < len(files):
        p = files[idx + 1].relative_to(NEWS_DIR).parts
        py, pm, pf = p
        pd = pf.replace(".md", "")
        prev_link = f'<a href="../../../../news/{py}/{pm}/{pd}/index.html">← {pd}</a>'

    if idx - 1 >= 0:
        n = files[idx - 1].relative_to(NEWS_DIR).parts
        ny, nm, nf = n
        nd = nf.replace(".md", "")
        next_link = f'<a href="../../../../news/{ny}/{nm}/{nd}/index.html">{nd} →</a>'

    if not prev_link and not next_link:
        return ""

    return f"""<div class="day-nav">
          {prev_link if prev_link else '<span class="nav-placeholder"></span>'}
          {next_link if next_link else '<span class="nav-placeholder"></span>'}
        </div>"""


# セクション見出し → 正規化ID / 表示ラベル のマッピング
_SECTION_MAP = {
    "今日の総括":               ("section-summary",   "今日の総括"),
    "注目3件":                  ("section-top3",      "注目3件"),
    "US":                       ("section-us",        "US"),
    "CN":                       ("section-cn",        "CN"),
    "JP":                       ("section-jp",        "JP"),
    "TECHBLOG（技術ブログ）":     ("section-techblog",  "TECHBLOG"),
    "RESEARCH（論文・技術ブログ）": ("section-research",  "RESEARCH"),
    "ペナルティ状況":             ("section-penalties", "ペナルティ"),
}

# フィルターボタンに表示するセクション（表示順）
_FILTER_SECTIONS = [
    "section-summary", "section-top3",
    "section-us", "section-cn", "section-jp",
    "section-techblog", "section-research",
]


def _wrap_article_sections(article_html: str) -> tuple[str, list[tuple[str, str]]]:
    """記事HTMLの <h2> を起点にセクションを <div class="article-section"> でラップする。

    Returns:
        (wrapped_html, sections): sections は [(id, label), ...] の検出済みセクションリスト
    """
    soup = BeautifulSoup(article_html, "html.parser")
    h2_tags = soup.find_all("h2")

    if not h2_tags:
        return article_html, []

    sections_found: list[tuple[str, str]] = []

    for h2 in h2_tags:
        heading_text = h2.get_text(strip=True)

        # セクションIDとラベルを決定
        section_id = None
        label = None
        for pattern, (sid, slabel) in _SECTION_MAP.items():
            if heading_text == pattern or heading_text.startswith(pattern):
                section_id = sid
                label = slabel
                break

        if not section_id:
            # マッピングにないセクションはスキップ（ラップしない）
            continue

        # h2 の id 属性を正規化
        h2["id"] = section_id
        sections_found.append((section_id, label))

        # h2 から次の h2 の手前まで兄弟要素を収集
        siblings = []
        for sib in list(h2.next_siblings):
            if sib.name == "h2":
                break
            siblings.append(sib)

        # ラップ用の div を作成
        wrapper = soup.new_tag("div", attrs={
            "class": "article-section",
            "data-section": section_id,
        })
        h2.wrap(wrapper)
        for sib in siblings:
            wrapper.append(sib)

    return str(soup), sections_found


def _section_filter_bar(sections: list[tuple[str, str]]) -> str:
    """検出されたセクションからフィルターボタンバーHTMLを生成する。"""
    # フィルター対象のセクションのみ抽出（表示順を維持）
    filter_sections = [
        (sid, label) for sid, label in sections
        if sid in _FILTER_SECTIONS
    ]

    if len(filter_sections) < 2:
        return ""

    buttons = ['<button class="section-filter-btn active" data-section="all">すべて</button>']
    for sid, label in filter_sections:
        buttons.append(
            f'<button class="section-filter-btn" data-section="{html.escape(sid)}">'
            f'{html.escape(label)}</button>'
        )
    return f'<div class="section-filter-bar">{"".join(buttons)}</div>'


def build_article_pages(files: list[Path], linkable_topics: set[str] | None = None) -> None:
    linkable_topics = linkable_topics or set()

    for idx, file in enumerate(files):
        rel_parts = file.relative_to(NEWS_DIR).parts
        year, month, filename = rel_parts
        day = filename.replace(".md", "")

        raw = file.read_text(encoding="utf-8")
        meta, body = strip_front_matter(raw)
        title = article_title_from_body(body, day)

        article_html = _md_to_html(body)
        article_html, sections = _wrap_article_sections(article_html)

        # トピック追跡ページがある topic_id はリンク化する
        if linkable_topics:
            article_html = re.sub(
                r"Topic: ([a-z0-9\-]+)",
                lambda m: (
                    f'Topic: <a href="../../../../topics/{_sanitize_dirname(m.group(1))}/index.html">{m.group(1)}</a>'
                    if m.group(1) in linkable_topics else m.group(0)
                ),
                article_html,
            )
        filter_bar = _section_filter_bar(sections)

        out_dir = SITE_DIR / "news" / year / month / day
        out_dir.mkdir(parents=True, exist_ok=True)

        tags = _parse_tags_from_meta(meta)
        tags_html = "".join(
            f'<a href="../../../../tags/{html.escape(_sanitize_dirname(t))}/index.html" class="tag">{html.escape(t)}</a>'
            for t in tags
        )
        tags_row = f'<div class="tag-row" style="margin-top:8px">{tags_html}</div>' if tags_html else ""

        day_nav = _day_nav_html(files, idx)

        body_html = f"""
  <div class="layout">
    <main class="content-area">
      <div class="article-detail">
        <a class="back-link" href="../../../../index.html">← Back to list</a>
        <div class="article-detail-header">
          <h1 class="article-detail-title">{html.escape(title)}</h1>
          <div class="article-detail-meta">
            {html.escape(meta.get('date', day))} / {html.escape(meta.get('total_items', ''))} items
          </div>
          {tags_row}
        </div>
        {filter_bar}
        <div class="article-body">
          {article_html}
        </div>
        {day_nav}
      </div>
    </main>
  </div>"""

        html_text = page_shell(title, body_html, root_rel="../../../../")
        (out_dir / "index.html").write_text(html_text, encoding="utf-8")


# ---------------------------------------------------------------------------
# タグページ
# ---------------------------------------------------------------------------

def build_tag_pages(files: list[Path]) -> None:
    """タグ別記事一覧ページを _site/tags/{タグ名}/index.html に生成する。"""
    tag_to_files: dict[str, list[Path]] = {}

    for file in files:
        raw = file.read_text(encoding="utf-8")
        meta, _ = strip_front_matter(raw)
        for tag in _parse_tags_from_meta(meta):
            tag_to_files.setdefault(tag, []).append(file)

    # 全タグ一覧ページ
    tags_dir = SITE_DIR / "tags"
    tags_dir.mkdir(parents=True, exist_ok=True)

    # 左サイドバーにタグナビ
    side_tag_links = "".join(
        f'<a class="side-link" href="{html.escape(_sanitize_dirname(tag))}/index.html">'
        f'{html.escape(tag)}<span class="side-count">{len(flist)}</span></a>'
        for tag, flist in sorted(tag_to_files.items(), key=lambda x: -len(x[1]))
    )

    tag_cloud = "".join(
        f'<a href="{html.escape(_sanitize_dirname(tag))}/index.html" class="tag">'
        f'{html.escape(tag)} ({len(flist)})</a>'
        for tag, flist in sorted(tag_to_files.items(), key=lambda x: -len(x[1]))
    )
    overview_body = f"""
  <div class="layout">
    <aside class="sidebar-left">
      <div class="side-section">
        <div class="side-heading">All Tags</div>
        {side_tag_links}
      </div>
    </aside>
    <main class="content-area">
      <div class="content-header">
        <div class="content-title">Tags</div>
        <div class="content-subtitle">{len(tag_to_files)} tags</div>
      </div>
      <div style="padding:16px 24px">
        <div class="sidebar-tag-cloud" style="gap:6px">
          {tag_cloud if tag_cloud else '<div class="empty-state">No tags.</div>'}
        </div>
      </div>
    </main>
  </div>"""
    (tags_dir / "index.html").write_text(
        page_shell("Tags - " + SITE_TITLE, overview_body, root_rel=".."),
        encoding="utf-8",
    )

    # 各タグの記事一覧ページ
    for tag, tag_files in tag_to_files.items():
        items_html = [_item_html(f, "../..") for f in tag_files]

        body_html = f"""
  <div class="layout">
    <aside class="sidebar-left">
      <div class="side-section">
        <div class="side-heading">All Tags</div>
        {side_tag_links}
      </div>
    </aside>
    <main class="content-area">
      <div class="content-header">
        <div class="content-title">{html.escape(tag)}</div>
        <div class="content-subtitle">{len(tag_files)} articles</div>
      </div>
      <div class="list-view">
        {''.join(items_html)}
      </div>
    </main>
  </div>"""

        tag_dir = tags_dir / _sanitize_dirname(tag)
        tag_dir.mkdir(parents=True, exist_ok=True)
        (tag_dir / "index.html").write_text(
            page_shell(f"{tag} - {SITE_TITLE}", body_html, root_rel="../.."),
            encoding="utf-8",
        )


# ---------------------------------------------------------------------------
# 検索インデックス & 検索ページ
# ---------------------------------------------------------------------------

def build_search_index(files: list[Path]) -> None:
    """_site/search-index.json を生成する。"""
    entries = []

    for file in files:
        rel_parts = file.relative_to(NEWS_DIR).parts
        year, month, filename = rel_parts
        day = filename.replace(".md", "")

        raw = file.read_text(encoding="utf-8")
        meta, body = strip_front_matter(raw)
        title = article_title_from_body(body, day)
        bullets = extract_summary_bullets(body, max_lines=3)
        summary = " ".join(bullets)

        entries.append({
            "date": day,
            "title": title,
            "summary": summary,
            "url": f"news/{year}/{month}/{day}/index.html",
            "tags": _parse_tags_from_meta(meta),
        })

    # Claude 記事も検索インデックスに含める
    entries.extend(_collect_claude_search_entries())

    (SITE_DIR / "search-index.json").write_text(
        json.dumps(entries, ensure_ascii=False, indent=None),
        encoding="utf-8",
    )


def build_search_page() -> None:
    """_site/search/index.html を生成する。"""
    search_dir = SITE_DIR / "search"
    search_dir.mkdir(parents=True, exist_ok=True)

    body_html = """
  <div class="layout">
    <main class="content-area">
      <div class="content-header" style="display:flex;align-items:center;gap:12px">
        <div class="content-title" style="flex-shrink:0">Search</div>
        <input id="search-input" class="search-input-full" type="search"
          placeholder="Type to search…" autocomplete="off" style="flex:1">
      </div>
      <div id="no-results">No matching articles found.</div>
      <div id="search-page-results" class="list-view"></div>
    </main>
  </div>"""

    (search_dir / "index.html").write_text(
        page_shell("Search - " + SITE_TITLE, body_html, root_rel=".."),
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# モデルまとめページ
# ---------------------------------------------------------------------------

MODELS_DIR = BASE_DIR / "models"

# テーブル分類: ヘッダーに含まれるキーワード → CSS クラス
_TABLE_CLASS_RULES = [
    (["順位"], "tbl-ranking"),
    (["入力", "出力", "コスパ"], "tbl-pricing"),
    (["リリース日"], "tbl-category"),
]


def _classify_model_tables(html_text: str) -> str:
    """テーブルの <thead> 内容を見て CSS クラスを付与する。"""
    soup = BeautifulSoup(html_text, "lxml")

    for table in soup.find_all("table"):
        header_text = ""
        thead = table.find("thead")
        if thead:
            header_text = thead.get_text(" ", strip=True)

        cls = "tbl-category"  # デフォルト
        for keywords, class_name in _TABLE_CLASS_RULES:
            if all(kw in header_text for kw in keywords):
                cls = class_name
                break

        table["class"] = table.get("class", []) + [cls]

    # BeautifulSoup が追加する html/body タグを除去して中身だけ返す
    body = soup.find("body")
    return body.decode_contents() if body else str(soup)


def _render_model_md_to_html(md_path: Path, back_href: str, back_label: str, root_rel: str, history_links_html: str = "") -> str:
    """モデルまとめ Markdown を HTML ページ文字列に変換する共通ヘルパー。"""
    raw = md_path.read_text(encoding="utf-8")
    meta, body = strip_front_matter(raw)
    report_date = meta.get("date", "")
    title = article_title_from_body(body, "最新AIモデルまとめ")

    raw_html = _md_to_html(body)
    article_html = _classify_model_tables(raw_html)

    body_html = f"""
  <div class="layout">
    <main class="content-area">
      <div class="article-detail">
        <a class="back-link" href="{back_href}">{back_label}</a>
        <div class="article-detail-header">
          <h1 class="article-detail-title">{html.escape(title)}</h1>
          <div class="article-detail-meta">Last updated: {html.escape(report_date)}</div>
        </div>
        <div class="article-body">
          {article_html}
        </div>
        {history_links_html}
      </div>
    </main>
  </div>"""

    return page_shell(title, body_html, root_rel=root_rel)


def build_model_page() -> None:
    """models/latest.md と models/history/*.md を HTML 化する。"""
    latest_md = MODELS_DIR / "latest.md"
    if not latest_md.exists():
        print("[info] models/latest.md not found, skipping model page")
        return

    out_dir = SITE_DIR / "models"
    out_dir.mkdir(parents=True, exist_ok=True)

    # history ファイルを収集（新しい順）
    history_dir = MODELS_DIR / "history"
    history_files = sorted(history_dir.glob("*.md"), reverse=True) if history_dir.exists() else []

    # 過去レポート一覧 HTML
    history_links = ""
    if history_files:
        links = []
        for hf in history_files:
            date_str = hf.stem
            links.append(
                f'<a href="history/{html.escape(date_str)}/index.html" '
                f'class="tag">{html.escape(date_str)}</a>'
            )
        history_links = f"""
        <div style="margin-top:24px;padding-top:16px;border-top:1px solid var(--border)">
          <div style="font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.5px;color:var(--text-tertiary);margin-bottom:8px">History</div>
          <div class="sidebar-tag-cloud" style="gap:6px">
            {"".join(links)}
          </div>
        </div>"""

    # latest ページ生成
    html_text = _render_model_md_to_html(
        latest_md,
        back_href="../index.html",
        back_label="← index に戻る",
        root_rel="..",
        history_links_html=history_links,
    )
    (out_dir / "index.html").write_text(html_text, encoding="utf-8")
    print(f"[info] built model page: {out_dir / 'index.html'}")

    # history 各ページ生成
    hist_out_dir = out_dir / "history"
    for hf in history_files:
        date_str = hf.stem
        page_dir = hist_out_dir / date_str
        page_dir.mkdir(parents=True, exist_ok=True)

        html_text = _render_model_md_to_html(
            hf,
            back_href="../../index.html",
            back_label="← 最新のモデルまとめに戻る",
            root_rel="../../..",
        )
        (page_dir / "index.html").write_text(html_text, encoding="utf-8")

    if history_files:
        print(f"[info] built {len(history_files)} model history page(s)")


# ---------------------------------------------------------------------------
# Claude エコシステム情報ページ
# ---------------------------------------------------------------------------

# カテゴリ定義 (ディレクトリ名, 表示名, 概要説明)
_CLAUDE_CATEGORIES = [
    ("releases",        "リリース情報",           "モデル・Claude Code・Console・API のアップデート情報"),
    ("guides",          "ガイド",                 "セットアップ手順・ワークフロー・ベストプラクティス"),
    ("tools",           "ツール比較",             "関連ツール比較・MCP サーバー・IDE 連携情報"),
    ("prompts",         "プロンプト",             "プロンプトテンプレート・エンジニアリング技法"),
    ("troubleshooting", "トラブルシューティング",   "よくあるエラーと対処法・環境別の問題"),
    ("ecosystem",       "エコシステム",            "料金・プラン・コミュニティ動向・競合比較"),
]

# カテゴリ別一覧に載せるトピックの最小記事数
CLAUDE_TOPIC_MIN_ARTICLES = 3

# カテゴリ名の逆引き辞書
_CLAUDE_CAT_LABELS = {d: l for d, l, _ in _CLAUDE_CATEGORIES}


def _read_claude_articles() -> list[tuple[str, str, Path]]:
    """claude/ 配下の Markdown ファイルを (category, slug, path) のリストで返す。
    _template.md と README.md は除外する。"""
    if not CLAUDE_DIR.exists():
        return []

    articles = []
    for cat_dir, _, _ in _CLAUDE_CATEGORIES:
        cat_path = CLAUDE_DIR / cat_dir
        if not cat_path.is_dir():
            continue
        for md_file in sorted(cat_path.glob("*.md"), reverse=True):
            if md_file.name.startswith("_"):
                continue
            slug = md_file.stem
            articles.append((cat_dir, slug, md_file))

    return articles


def _claude_summary_from_body(body: str) -> str:
    """Markdown 本文から概要テキストを抽出する（見出し・区切り・テーブル・リスト行を除く）。"""
    lines = []
    for l in body.splitlines():
        s = l.strip()
        if not s:
            continue
        if s.startswith(("#", "---", "|", "- ", "* ", "```")):
            continue
        lines.append(s)
        if len(lines) >= 2:
            break
    text = " ".join(lines)[:120]
    # Markdown 記法を除去
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    return text


def _claude_article_item(category: str, slug: str, meta: dict, title: str, root_rel: str,
                          summary: str = "") -> str:
    """Claude 記事の一覧アイテム HTML を返す。"""
    root_rel = root_rel.rstrip("/")
    target = f"{root_rel}/claude/{category}/{slug}/index.html"
    date_str = meta.get("date", "")
    tags = _parse_tags_from_meta(meta)
    tags_html = "".join(
        f'<span class="tag">{html.escape(t)}</span>'
        for t in tags[:5]
    )
    tags_row = f'<div class="tag-row">{tags_html}</div>' if tags_html else ''

    return f"""<a class="list-row" href="{target}">
      <div class="list-row-title">{html.escape(title)}</div>
      <div class="list-row-summary">{html.escape(summary)}</div>
      <div class="list-row-meta">
        <span class="meta-date">{html.escape(date_str)}</span>
        <span class="tag">{html.escape(category)}</span>
        {tags_row}
      </div>
    </a>"""


def _rewrite_claude_md_links(html_text: str) -> str:
    """Claude 記事 HTML 内の .md 相対リンクを生成後の HTML パスに変換する。

    Markdown ソースでは ``../category/slug.md`` と記述するが、
    生成先は ``_site/claude/{cat}/{slug}/index.html`` で1段深いため、
    ``../../category/slug/index.html`` に書き換える必要がある。
    """
    # ../category/slug.md → ../../category/slug/index.html
    html_text = re.sub(
        r'href="\.\./([^/]+)/([^"]+)\.md"',
        r'href="../../\1/\2/index.html"',
        html_text,
    )
    # ../README.md → ../../index.html
    html_text = re.sub(
        r'href="\.\./README\.md"',
        r'href="../../index.html"',
        html_text,
    )
    return html_text


def _read_claude_daily_entries(articles: list[tuple[str, str, Path]]) -> dict[str, list[dict]]:
    """トピック別ファイルの日付セクション（## YYYY-MM-DD）を読み、{日付: [記事]} に組み直す。

    記事はトピック別ファイルに追記されていくため、ファイル単位では
    「その日に増えた記事」が分からない。日次ページ用に記事単位へ分解する。
    """
    by_date: dict[str, list[dict]] = {}
    for cat, slug, md_file in articles:
        _, body = strip_front_matter(md_file.read_text(encoding="utf-8"))
        parts = re.split(r"^## (\d{4}-\d{2}-\d{2})[ \t]*$", body, flags=re.MULTILINE)
        for i in range(1, len(parts), 2):
            # 次の日付以外の見出し（関連リンク・更新履歴など）より後ろは記事ではない
            section = re.split(r"^## ", parts[i + 1], maxsplit=1, flags=re.MULTILINE)[0]
            for block in re.split(r"^### ", section, flags=re.MULTILINE)[1:]:
                lines = block.splitlines()
                rest = "\n".join(lines[1:])
                src = re.search(r"\*\*ソース\*\*: \[([^\]]*)\]\(([^)\s]*)\)", rest)
                score = re.search(r"\*\*重要度\*\*: (\d+)", rest)
                summary = " ".join(
                    l.strip() for l in lines[1:]
                    if l.strip() and not l.strip().startswith(("- **", "---"))
                )
                by_date.setdefault(parts[i], []).append({
                    "title": lines[0].strip(),
                    "summary": summary,
                    "source": src.group(1) if src else "",
                    "link": src.group(2) if src else "",
                    "score": int(score.group(1)) if score else 0,
                    "category": cat,
                    "slug": slug,
                })

    for entries in by_date.values():
        entries.sort(key=lambda e: e["score"], reverse=True)
    return by_date


def _claude_daily_entry_html(entry: dict) -> str:
    """日次ページの1記事分の HTML を返す（article-body 内に置く）。"""
    title = html.escape(entry["title"])
    if entry["link"]:
        title = f'<a href="{html.escape(_safe_url(entry["link"]))}">{title}</a>'
    cat_label = html.escape(_CLAUDE_CAT_LABELS.get(entry["category"], entry["category"]))
    topic_href = f'../../{entry["category"]}/{entry["slug"]}/index.html'
    meta = [f"重要度: {entry['score']}/10", f"カテゴリ: {cat_label}"]
    if entry["source"]:
        meta.append(f"ソース: {html.escape(entry['source'])}")
    meta.append(f'トピック: <a href="{topic_href}">{html.escape(entry["slug"])}</a>')
    meta_html = "".join(f"<li>{m}</li>" for m in meta)
    return f"<h3>{title}</h3><p>{html.escape(entry['summary'])}</p><ul>{meta_html}</ul>"


_MODEL_STATE_LABELS = {"Active": "提供中", "Legacy": "旧世代", "Deprecated": "廃止予定", "Retired": "廃止済み"}
_MODEL_STATE_ORDER = {"Deprecated": 0, "Active": 1, "Legacy": 1, "Retired": 2}


def _parse_english_date(text: str) -> datetime | None:
    """"January 22, 2027" や "Not sooner than September 28, 2027" から日付を取り出す。"""
    m = re.search(r"[A-Z][a-z]+ \d{1,2}, \d{4}", text or "")
    if not m:
        return None
    try:
        return datetime.strptime(m.group(0), "%B %d, %Y").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _sort_model_rows(rows: list[dict]) -> list[dict]:
    """廃止予定（廃止日が近い順）→ 提供中 → 廃止済み（新しい順）に並べる。"""
    far = datetime.max.replace(tzinfo=timezone.utc)

    def key(row: dict):
        order = _MODEL_STATE_ORDER.get(row["state"], 1)
        date = _parse_english_date(row["retirement"]) or far
        stamp = date.timestamp() if date is not far else float("inf")
        return (order, -stamp if order == 2 else stamp, row["model"])

    return sorted(rows, key=key)


def _build_claude_model_calendar(out_base: Path) -> bool:
    """モデル廃止カレンダー (_site/claude/models/index.html) を生成する。スナップショットがなければ何もしない。"""
    if not MODEL_STATUS_FILE.exists():
        return False
    snapshot = json.loads(MODEL_STATUS_FILE.read_text(encoding="utf-8"))
    rows = snapshot.get("models", [])
    if not rows:
        return False

    in_use = {id(find_model_row(rows, m)) for m in (MODEL, CLAUDE_MODEL)}
    now = datetime.now(timezone.utc)
    trs = []
    for row in _sort_model_rows(rows):
        notes = []
        if id(row) in in_use:
            notes.append("<strong>このサイトで使用中</strong>")
        retire = _parse_english_date(row["retirement"])
        if row["state"] == "Deprecated" and retire:
            notes.append(f"あと {max(0, (retire - now).days)} 日")
        trs.append(
            f"<tr><td><code>{html.escape(row['model'])}</code></td>"
            f"<td>{html.escape(_MODEL_STATE_LABELS.get(row['state'], row['state']))}</td>"
            f"<td>{html.escape(row['deprecated'])}</td>"
            f"<td>{html.escape(row['retirement'])}</td>"
            f"<td>{' / '.join(notes)}</td></tr>"
        )

    body = f"""
  <div class="layout">
    <main class="content-area">
      <div class="article-detail">
        <a class="back-link" href="../index.html">← Claude Info</a>
        <div class="article-detail-header">
          <h1 class="article-detail-title">Claude モデル廃止カレンダー</h1>
          <div class="article-detail-meta">{len(rows)} models / 取得日: {html.escape(snapshot.get('fetched', ''))}</div>
        </div>
        <div class="article-body">
          <p>Anthropic 公式の <a href="https://platform.claude.com/docs/en/about-claude/model-deprecations">Model deprecations</a> の表を、廃止日が近い順に並べ直したものです。廃止日を過ぎたモデルへの API リクエストは失敗します。</p>
          <table>
            <thead><tr><th>モデル ID</th><th>状態</th><th>非推奨化</th><th>廃止日</th><th>備考</th></tr></thead>
            <tbody>{''.join(trs)}</tbody>
          </table>
        </div>
      </div>
    </main>
  </div>"""
    out_dir = out_base / "models"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(
        page_shell(f"Claude モデル廃止カレンダー - {SITE_TITLE}", body, root_rel="../.."),
        encoding="utf-8",
    )
    return True


def _claude_release_summary_html(summary: str) -> str:
    """「変更点: … 影響: … 必要な対応: …」形式の要約を項目ごとのリストにする。形式が違えばそのまま段落にする。"""
    parts = re.split(r"(変更点|影響|必要な対応)[:：]\s*", summary)
    if len(parts) < 7:
        return f"<p>{html.escape(summary)}</p>"
    items = "".join(
        f"<li><strong>{parts[i]}</strong>: {html.escape(parts[i + 1].strip())}</li>"
        for i in range(1, len(parts) - 1, 2)
    )
    return f"<ul>{items}</ul>"


def _build_claude_code_updates(out_base: Path, daily: dict[str, list[dict]]) -> bool:
    """Claude Code のリリース記事だけを新しい順に並べたページ (_site/claude/claude-code/index.html) を生成する。"""
    sections = []
    count = 0
    for day in sorted(daily, reverse=True):
        releases = [e for e in daily[day] if e["source"] == "Claude Code Releases"]
        for e in releases:
            title = html.escape(e["title"])
            if e["link"]:
                title = f'<a href="{html.escape(_safe_url(e["link"]))}">{title}</a>'
            sections.append(f"<h3>{title} <small>({day})</small></h3>{_claude_release_summary_html(e['summary'])}")
            count += 1
    if not sections:
        return False

    body = f"""
  <div class="layout">
    <main class="content-area">
      <div class="article-detail">
        <a class="back-link" href="../index.html">← Claude Info</a>
        <div class="article-detail-header">
          <h1 class="article-detail-title">Claude Code 更新履歴</h1>
          <div class="article-detail-meta">{count} releases（新しい順）</div>
        </div>
        <div class="article-body">
          {''.join(sections)}
        </div>
      </div>
    </main>
  </div>"""
    out_dir = out_base / "claude-code"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(
        page_shell(f"Claude Code 更新履歴 - {SITE_TITLE}", body, root_rel="../.."),
        encoding="utf-8",
    )
    return True


def build_claude_pages() -> None:
    """claude/ 配下の Markdown を _site/claude/ に HTML 化する。"""
    articles = _read_claude_articles()
    if not articles:
        print("[info] no claude articles found, skipping claude pages")
        return

    out_base = SITE_DIR / "claude"
    out_base.mkdir(parents=True, exist_ok=True)

    # --- カテゴリ別集計 ---
    cat_counts: dict[str, int] = {}
    for cat, _, _ in articles:
        cat_counts[cat] = cat_counts.get(cat, 0) + 1

    # --- カテゴリ概要カード HTML ---
    cat_cards_html = []
    for cat_dir, cat_label, cat_desc in _CLAUDE_CATEGORIES:
        cnt = cat_counts.get(cat_dir, 0)
        count_text = f'{cnt} articles' if cnt > 0 else 'Coming soon'
        link = f'<a class="cat-card-link" href="category/{cat_dir}/index.html">View →</a>' if cnt > 0 else ''
        cat_cards_html.append(f"""
          <div class="cat-card">
            <div class="cat-card-name">{html.escape(cat_label)} <span style="color:var(--text-tertiary);font-size:12px">({count_text})</span></div>
            <div class="cat-card-desc">{html.escape(cat_desc)}</div>
            {link}
          </div>""")

    # --- サイドナビ HTML（記事があるカテゴリのみリンク） ---
    side_links = []
    for cat_dir, cat_label, _ in _CLAUDE_CATEGORIES:
        cnt = cat_counts.get(cat_dir, 0)
        if cnt > 0:
            side_links.append(
                f'<a class="side-link" href="category/{cat_dir}/index.html">'
                f'{html.escape(cat_label)}<span class="side-count">{cnt}</span></a>'
            )
        else:
            side_links.append(
                f'<span class="side-link" style="color:rgba(255,255,255,.2);cursor:default">'
                f'{html.escape(cat_label)}<span class="side-count">0</span></span>'
            )
    side_nav_html = "".join(side_links)

    # --- 日次ページ (_site/claude/daily/{date}/index.html) ---
    daily = _read_claude_daily_entries(articles)
    days = sorted(daily, reverse=True)
    for idx, day in enumerate(days):
        entries = daily[day]
        prev_link = f'<a href="../{days[idx + 1]}/index.html">← {days[idx + 1]}</a>' if idx + 1 < len(days) else ""
        next_link = f'<a href="../{days[idx - 1]}/index.html">{days[idx - 1]} →</a>' if idx > 0 else ""
        daily_body = f"""
  <div class="layout">
    <main class="content-area">
      <div class="article-detail">
        <a class="back-link" href="../../index.html">← Claude Info</a>
        <div class="article-detail-header">
          <h1 class="article-detail-title">Claude Info Daily - {day}</h1>
          <div class="article-detail-meta">{day} / {len(entries)} items（重要度順）</div>
        </div>
        <div class="article-body">
          {''.join(_claude_daily_entry_html(e) for e in entries)}
        </div>
        <div class="day-nav">
          {prev_link or '<span class="nav-placeholder"></span>'}
          {next_link or '<span class="nav-placeholder"></span>'}
        </div>
      </div>
    </main>
  </div>"""
        day_out = out_base / "daily" / day
        day_out.mkdir(parents=True, exist_ok=True)
        (day_out / "index.html").write_text(
            page_shell(f"Claude Info Daily - {day} - {SITE_TITLE}", daily_body, root_rel="../../.."),
            encoding="utf-8",
        )

    # --- インデックスページ (_site/claude/index.html): 日次ページの一覧（新しい順） ---
    day_rows: list[str] = []
    for day in days:
        entries = daily[day]
        top_titles = " / ".join(e["title"] for e in entries[:3])
        present = {e["category"] for e in entries}
        cat_tags = "".join(
            f'<span class="tag">{html.escape(cat_label)}</span>'
            for cat_dir, cat_label, _ in _CLAUDE_CATEGORIES if cat_dir in present
        )
        day_rows.append(f"""<a class="list-row" href="daily/{day}/index.html">
      <div class="list-row-title">{day}（{len(entries)}件）</div>
      <div class="list-row-summary">{html.escape(top_titles)}</div>
      <div class="list-row-meta">
        <div class="tag-row">{cat_tags}</div>
      </div>
    </a>""")
    articles_section = "".join(day_rows) if day_rows else '<p class="preview">記事がありません。</p>'
    total_entries = sum(len(v) for v in daily.values())

    # --- 実務向けの参照ページ（生成できたものだけリンクする） ---
    reference_links = []
    if _build_claude_code_updates(out_base, daily):
        reference_links.append('<a class="side-link" href="claude-code/index.html">Claude Code 更新履歴</a>')
    if _build_claude_model_calendar(out_base):
        reference_links.append('<a class="side-link" href="models/index.html">モデル廃止カレンダー</a>')
    reference_nav_html = ""
    if reference_links:
        reference_nav_html = f"""
      <div class="side-section">
        <div class="side-heading">Reference</div>
        {''.join(reference_links)}
      </div>"""

    body_html = f"""
  <div class="layout">
    <aside class="sidebar-left">
      <div class="side-section">
        <div class="side-heading">Categories</div>
        {side_nav_html}
      </div>{reference_nav_html}
    </aside>
    <main class="content-area">
      <div class="content-header">
        <div class="content-title">Claude Ecosystem</div>
        <div class="content-subtitle">{total_entries} articles / {len(days)} days / {len(articles)} topics</div>
      </div>
      <div class="cat-grid">
        {''.join(cat_cards_html)}
      </div>
      <div class="list-view">
        {articles_section}
      </div>
    </main>
    <aside class="sidebar-right">
      <div class="sidebar-section">
        <div class="sidebar-section-title">Navigation</div>
        <a class="sidebar-link" href="../index.html">Daily Reports</a>
        <a class="sidebar-link" href="../models/index.html">Model Report</a>
        <a class="sidebar-link" href="../search/index.html">Search</a>
      </div>
    </aside>
  </div>"""
    (out_base / "index.html").write_text(
        page_shell("Claude エコシステム情報 - " + SITE_TITLE, body_html, root_rel=".."),
        encoding="utf-8",
    )

    # --- カテゴリ別一覧ページ (_site/claude/category/{cat}/index.html) ---
    # 記事が1〜2本だけのトピックが大半を占めるため、一覧には主要トピックだけを最終更新が新しい順に出す。
    # 小さいトピックのページ自体は生成され、日次ページと検索から辿れる。
    topic_dates: dict[tuple[str, str], list[str]] = {}
    for day, entries in daily.items():
        for e in entries:
            topic_dates.setdefault((e["category"], e["slug"]), []).append(day)

    for cat_dir, cat_label, _ in _CLAUDE_CATEGORIES:
        cat_articles = [(c, s, p) for c, s, p in articles if c == cat_dir]
        if not cat_articles:
            continue

        listed: list[tuple[str, str]] = []  # (最終更新日, item_html)
        for cat, slug, md_file in cat_articles:
            dates = topic_dates.get((cat, slug), [])
            # 日付セクションを持たない手書きのガイドは件数に関係なく残す
            if dates and len(dates) < CLAUDE_TOPIC_MIN_ARTICLES:
                continue
            raw = md_file.read_text(encoding="utf-8")
            meta, body = strip_front_matter(raw)
            title = article_title_from_body(body, slug)
            summary = _claude_summary_from_body(body)
            last_updated = max(dates) if dates else str(meta.get("updated", meta.get("date", ""))).strip("'")
            listed.append((
                last_updated,
                _claude_article_item(cat, slug, {**meta, "date": last_updated}, title, "../../..", summary=summary),
            ))
        listed.sort(key=lambda x: x[0], reverse=True)
        items_html = [item for _, item in listed]

        cat_body = f"""
  <div class="layout">
    <aside class="sidebar-left">
      <div class="side-section">
        <div class="side-heading">Categories</div>
        {side_nav_html.replace('category/', '../')}
      </div>
    </aside>
    <main class="content-area">
      <div class="content-header">
        <a class="back-link" href="../../index.html" style="margin-bottom:4px">← Claude Info</a>
        <div class="content-title">{html.escape(cat_label)}</div>
        <div class="content-subtitle">主要トピック {len(items_html)} 件（記事{CLAUDE_TOPIC_MIN_ARTICLES}本以上・更新が新しい順） / 全 {len(cat_articles)} トピック</div>
      </div>
      <div class="list-view">
        {''.join(items_html)}
      </div>
    </main>
  </div>"""

        cat_out = out_base / "category" / cat_dir
        cat_out.mkdir(parents=True, exist_ok=True)
        (cat_out / "index.html").write_text(
            page_shell(f"{cat_label} - Claude Info - {SITE_TITLE}", cat_body, root_rel="../../.."),
            encoding="utf-8",
        )

    # --- 個別記事ページ (_site/claude/{category}/{slug}/index.html) ---
    article_count = 0
    for cat, slug, md_file in articles:
        raw = md_file.read_text(encoding="utf-8")
        meta, body = strip_front_matter(raw)
        title = article_title_from_body(body, slug)

        article_html = _md_to_html(body)
        article_html = _rewrite_claude_md_links(article_html)
        updated = meta.get("updated", meta.get("date", ""))
        cat_label = _CLAUDE_CAT_LABELS.get(cat, cat)

        tags = _parse_tags_from_meta(meta)
        tags_html = "".join(
            f'<span class="tag">{html.escape(t)}</span>'
            for t in tags
        )
        tags_row = f'<div class="tag-row" style="margin-top:8px">{tags_html}</div>' if tags_html else ""

        detail_body = f"""
  <div class="layout">
    <main class="content-area">
      <div class="article-detail">
        <a class="back-link" href="../../index.html">← Claude Info</a>
        <div class="article-detail-header">
          <h1 class="article-detail-title">{html.escape(title)}</h1>
          <div class="article-detail-meta">{html.escape(cat_label)} / Updated: {html.escape(updated)}</div>
          {tags_row}
        </div>
        <div class="article-body">
          {article_html}
        </div>
      </div>
    </main>
  </div>"""

        art_out = out_base / cat / slug
        art_out.mkdir(parents=True, exist_ok=True)
        (art_out / "index.html").write_text(
            page_shell(f"{title} - Claude Info - {SITE_TITLE}", detail_body, root_rel="../../.."),
            encoding="utf-8",
        )
        article_count += 1

    print(f"[info] built claude pages: {article_count} article(s), {len([c for c in cat_counts if cat_counts[c] > 0])} category page(s)")


def _collect_claude_search_entries() -> list[dict]:
    """Claude 記事の検索インデックスエントリを返す。"""
    articles = _read_claude_articles()
    entries = []

    for cat, slug, md_file in articles:
        raw = md_file.read_text(encoding="utf-8")
        meta, body = strip_front_matter(raw)
        title = article_title_from_body(body, slug)

        # 本文から最初の数行を summary として抽出
        lines = [l.strip() for l in body.splitlines()
                 if l.strip() and not l.strip().startswith("#") and not l.strip().startswith("---")]
        summary = " ".join(lines[:3])[:200]

        entries.append({
            "date": meta.get("date", ""),
            "title": title,
            "summary": summary,
            "url": f"claude/{cat}/{slug}/index.html",
            "tags": _parse_tags_from_meta(meta),
        })

    return entries


# ---------------------------------------------------------------------------
# お気に入りページ
# ---------------------------------------------------------------------------

FAV_FILE = BASE_DIR / "data" / "favorites.yaml"


def _load_favorites() -> list[dict]:
    if not FAV_FILE.exists():
        return []
    with open(FAV_FILE, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    return data.get("favorites", []) or []


def _fav_item_html(fav: dict, root_rel: str) -> str:
    """お気に入り記事の一覧アイテムHTMLを返す。"""
    root_rel = root_rel.rstrip("/")
    title = fav.get("title", fav.get("url", ""))
    url = fav.get("url", "")
    source_date = fav.get("source_date", "")
    added = fav.get("added", "")
    memo = fav.get("memo", "")
    user_tags = fav.get("user_tags", [])

    tags_html = "".join(
        f'<a class="fav-tag" href="{root_rel}/favorites/tags/{html.escape(_sanitize_dirname(t))}/index.html">{html.escape(t)}</a>'
        for t in user_tags
    )
    memo_html = f'<div class="fav-memo">{html.escape(memo)}</div>' if memo else ""

    return f"""<a class="list-row" href="{html.escape(_safe_url(url))}" target="_blank" rel="noopener">
      <div class="list-row-title">{html.escape(title)}</div>
      {memo_html}
      <div class="list-row-meta">
        <span class="meta-date">{html.escape(source_date)}</span>
        <span class="fav-source">added {html.escape(added)}</span>
        <span class="tag-row">{tags_html}</span>
      </div>
    </a>"""


def build_favorites_pages() -> None:
    """お気に入りページを _site/favorites/ に生成する。"""
    favorites = _load_favorites()
    fav_dir = SITE_DIR / "favorites"
    fav_dir.mkdir(parents=True, exist_ok=True)

    # タグ集計
    tag_to_favs: dict[str, list[dict]] = {}
    for fav in favorites:
        for t in fav.get("user_tags", []):
            tag_to_favs.setdefault(t, []).append(fav)

    # サイドバー: タグナビ
    side_tag_links = ""
    if tag_to_favs:
        side_tag_links = "".join(
            f'<a class="side-link" href="tags/{html.escape(_sanitize_dirname(tag))}/index.html">'
            f'{html.escape(tag)}<span class="side-count">{len(flist)}</span></a>'
            for tag, flist in sorted(tag_to_favs.items(), key=lambda x: -len(x[1]))
        )

    # --- 全件一覧ページ ---
    items_html = [_fav_item_html(f, "..") for f in favorites]

    tag_cloud = ""
    if tag_to_favs:
        tag_cloud = "".join(
            f'<a href="tags/{html.escape(_sanitize_dirname(tag))}/index.html" class="fav-tag">'
            f'{html.escape(tag)} ({len(flist)})</a>'
            for tag, flist in sorted(tag_to_favs.items(), key=lambda x: -len(x[1]))
        )

    body_html = f"""
  <div class="layout">
    <aside class="sidebar-left">
      <div class="side-section">
        <div class="side-heading">Favorite Tags</div>
        {side_tag_links if side_tag_links else '<span class="side-link" style="color:rgba(255,255,255,.2)">No tags yet</span>'}
      </div>
    </aside>
    <main class="content-area">
      <div class="content-header">
        <div class="content-title">Favorites</div>
        <div class="content-subtitle">{len(favorites)} articles</div>
      </div>
      <div style="padding:12px 24px">
        <div class="sidebar-tag-cloud" style="gap:6px">
          {tag_cloud if tag_cloud else ""}
        </div>
      </div>
      <div class="list-view">
        {''.join(items_html) if items_html else '<div class="empty-state">No favorites yet. Use <code>python -m scripts.favorites add URL --tags tag1,tag2</code> to add.</div>'}
      </div>
    </main>
  </div>"""

    (fav_dir / "index.html").write_text(
        page_shell("Favorites - " + SITE_TITLE, body_html, root_rel=".."),
        encoding="utf-8",
    )

    # --- タグ別ページ ---
    tags_dir = fav_dir / "tags"
    for tag, tag_favs in tag_to_favs.items():
        items_html = [_fav_item_html(f, "../../..") for f in tag_favs]

        tag_body = f"""
  <div class="layout">
    <aside class="sidebar-left">
      <div class="side-section">
        <div class="side-heading">Favorite Tags</div>
        {side_tag_links.replace('tags/', '../')}
      </div>
    </aside>
    <main class="content-area">
      <div class="content-header">
        <a class="back-link" href="../../index.html">← Favorites</a>
        <div class="content-title">{html.escape(tag)}</div>
        <div class="content-subtitle">{len(tag_favs)} articles</div>
      </div>
      <div class="list-view">
        {''.join(items_html)}
      </div>
    </main>
  </div>"""

        tag_dir = tags_dir / _sanitize_dirname(tag)
        tag_dir.mkdir(parents=True, exist_ok=True)
        (tag_dir / "index.html").write_text(
            page_shell(f"{tag} - Favorites - {SITE_TITLE}", tag_body, root_rel="../../.."),
            encoding="utf-8",
        )

    print(f"[info] built favorites: {len(favorites)} article(s), {len(tag_to_favs)} tag(s)")


# ---------------------------------------------------------------------------
# ダッシュボード / 統計ページ
# ---------------------------------------------------------------------------

def _load_metrics_data() -> dict:
    metrics_file = BASE_DIR / "data" / "metrics.json"
    if not metrics_file.exists():
        return {}
    try:
        return json.loads(metrics_file.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _collect_tag_stats(files: list[Path]) -> dict[str, int]:
    """日報ファイルから各タグの記事出現回数を集計する。"""
    from collections import Counter
    tag_counts: Counter = Counter()

    for f in files:
        try:
            text = f.read_text(encoding="utf-8")
        except Exception:
            continue

        for line in text.splitlines():
            if line.startswith("- Tags: "):
                tags = [t.strip() for t in line[len("- Tags: "):].split(",") if t.strip()]
                tag_counts.update(tags)
    return dict(tag_counts.most_common())


def build_dashboard_page() -> None:
    """メトリクスと日報データからダッシュボードページを生成する。"""
    metrics = _load_metrics_data()
    if not metrics:
        print("[warn] metrics.json がないためダッシュボードをスキップします")
        return

    dash_dir = SITE_DIR / "dashboard"
    dash_dir.mkdir(parents=True, exist_ok=True)

    # --- データ準備 ---
    sorted_dates = sorted(metrics.keys())

    # 収集数推移
    dates_json = json.dumps(sorted_dates)
    total_raw = json.dumps([metrics[d].get("collection", {}).get("total_raw", 0) for d in sorted_dates])
    total_new = json.dumps([metrics[d].get("collection", {}).get("total_new", 0) for d in sorted_dates])

    # 本文取得成功率推移
    body_rates = json.dumps([
        round(metrics[d].get("body_fetch", {}).get("success_rate", 0) * 100, 1)
        for d in sorted_dates
    ])

    # ソース稼働率（0件でない日の割合）
    all_sources: set[str] = set()
    for d in sorted_dates:
        all_sources.update(metrics[d].get("collection", {}).get("by_source", {}).keys())

    source_uptime: list[dict] = []
    for src in sorted(all_sources):
        active_days = sum(
            1 for d in sorted_dates
            if metrics[d].get("collection", {}).get("by_source", {}).get(src, 0) > 0
        )
        rate = round(active_days / len(sorted_dates) * 100, 1) if sorted_dates else 0
        source_uptime.append({"name": src, "rate": rate})
    source_uptime.sort(key=lambda x: x["rate"])
    source_names_json = json.dumps([s["name"] for s in source_uptime], ensure_ascii=False)
    source_rates_json = json.dumps([s["rate"] for s in source_uptime])

    # importance 分布（最新回）
    latest_key = sorted_dates[-1] if sorted_dates else ""
    latest_dist = metrics.get(latest_key, {}).get("summarization", {}).get("importance_distribution", {})
    dist_labels = json.dumps(list(latest_dist.keys()))
    dist_values = json.dumps(list(latest_dist.values()))

    # タグ統計（全日報から集計）
    news_files = sorted(NEWS_DIR.rglob("*.md"))
    news_files = [f for f in news_files if not f.name.startswith(("prev-", "test-"))]
    tag_stats = _collect_tag_stats(news_files)
    tag_names_json = json.dumps(list(tag_stats.keys()), ensure_ascii=False)
    tag_values_json = json.dumps(list(tag_stats.values()))

    # 実行時間の推移
    elapsed_data = json.dumps([
        round(metrics[d].get("elapsed_seconds", 0), 1)
        for d in sorted_dates
    ])

    # サマリーカード用の数値
    latest = metrics.get(latest_key, {})
    summary_cards = {
        "date": latest_key,
        "total_raw": latest.get("collection", {}).get("total_raw", 0),
        "total_new": latest.get("collection", {}).get("total_new", 0),
        "body_rate": latest.get("body_fetch", {}).get("success_rate", 0),
        "articles": latest.get("output", {}).get("total_items", 0),
        "penalties": latest.get("output", {}).get("active_penalties", 0),
        "elapsed": latest.get("elapsed_seconds", 0),
        "sources": len(all_sources),
        "days": len(sorted_dates),
    }

    body_rate_pct = f"{summary_cards['body_rate']:.0%}" if isinstance(summary_cards['body_rate'], float) else "?"
    elapsed_str = f"{summary_cards['elapsed']:.0f}s" if isinstance(summary_cards['elapsed'], (int, float)) else "?"

    body_html = f"""
  <div class="layout">
    <main class="content-area">
      <div class="content-header">
        <div class="content-title">Dashboard</div>
        <div class="content-subtitle">Pipeline metrics — {summary_cards['days']} days, {summary_cards['sources']} sources</div>
      </div>
      <div style="padding:16px 24px">

        <!-- サマリーカード -->
        <div class="dash-cards">
          <div class="dash-card">
            <div class="dash-card-label">Latest Run</div>
            <div class="dash-card-value">{html.escape(summary_cards['date'])}</div>
          </div>
          <div class="dash-card">
            <div class="dash-card-label">Collected</div>
            <div class="dash-card-value">{summary_cards['total_raw']}</div>
          </div>
          <div class="dash-card">
            <div class="dash-card-label">New Articles</div>
            <div class="dash-card-value">{summary_cards['total_new']}</div>
          </div>
          <div class="dash-card">
            <div class="dash-card-label">Body Fetch Rate</div>
            <div class="dash-card-value">{body_rate_pct}</div>
          </div>
          <div class="dash-card">
            <div class="dash-card-label">Output Articles</div>
            <div class="dash-card-value">{summary_cards['articles']}</div>
          </div>
          <div class="dash-card">
            <div class="dash-card-label">Execution Time</div>
            <div class="dash-card-value">{elapsed_str}</div>
          </div>
        </div>

        <!-- グラフ -->
        <div class="dash-grid">
          <div class="dash-chart-box">
            <h3 class="dash-chart-title">Collection Trend</h3>
            <canvas id="chart-collection"></canvas>
          </div>
          <div class="dash-chart-box">
            <h3 class="dash-chart-title">Body Fetch Rate (%)</h3>
            <canvas id="chart-bodyrate"></canvas>
          </div>
          <div class="dash-chart-box">
            <h3 class="dash-chart-title">Execution Time (sec)</h3>
            <canvas id="chart-elapsed"></canvas>
          </div>
          <div class="dash-chart-box">
            <h3 class="dash-chart-title">Importance Distribution (Latest)</h3>
            <canvas id="chart-importance"></canvas>
          </div>
          <div class="dash-chart-box dash-chart-wide">
            <h3 class="dash-chart-title">Source Uptime Rate (%)</h3>
            <canvas id="chart-sources"></canvas>
          </div>
          <div class="dash-chart-box">
            <h3 class="dash-chart-title">Popular Tags (All Time)</h3>
            <canvas id="chart-tags"></canvas>
          </div>
        </div>

      </div>
    </main>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/chart.js@4/dist/chart.umd.min.js"></script>
  <script>
  (function() {{
    const COLORS = {{
      accent: '#7b8fff',
      accentDim: 'rgba(123,143,255,0.25)',
      green: '#4ade80',
      greenDim: 'rgba(74,222,128,0.25)',
      orange: '#fb923c',
      orangeDim: 'rgba(251,146,60,0.25)',
      purple: '#c084fc',
      purpleDim: 'rgba(192,132,252,0.25)',
      text: '#c5c8d4',
      grid: 'rgba(255,255,255,0.06)',
    }};

    Chart.defaults.color = COLORS.text;
    Chart.defaults.borderColor = COLORS.grid;
    Chart.defaults.font.family = '-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif';
    Chart.defaults.font.size = 12;
    Chart.defaults.plugins.legend.labels.boxWidth = 12;

    const dates = {dates_json};

    // 1. Collection Trend
    new Chart(document.getElementById('chart-collection'), {{
      type: 'line',
      data: {{
        labels: dates,
        datasets: [
          {{ label: 'Total Collected', data: {total_raw}, borderColor: COLORS.accent, backgroundColor: COLORS.accentDim, fill: true, tension: 0.3 }},
          {{ label: 'New Articles', data: {total_new}, borderColor: COLORS.green, backgroundColor: COLORS.greenDim, fill: true, tension: 0.3 }},
        ]
      }},
      options: {{ responsive: true, plugins: {{ legend: {{ position: 'top' }} }} }}
    }});

    // 2. Body Fetch Rate
    new Chart(document.getElementById('chart-bodyrate'), {{
      type: 'line',
      data: {{
        labels: dates,
        datasets: [{{ label: 'Success Rate (%)', data: {body_rates}, borderColor: COLORS.green, backgroundColor: COLORS.greenDim, fill: true, tension: 0.3 }}]
      }},
      options: {{ responsive: true, scales: {{ y: {{ min: 0, max: 100 }} }}, plugins: {{ legend: {{ display: false }} }} }}
    }});

    // 3. Execution Time
    new Chart(document.getElementById('chart-elapsed'), {{
      type: 'bar',
      data: {{
        labels: dates,
        datasets: [{{ label: 'Seconds', data: {elapsed_data}, backgroundColor: COLORS.purpleDim, borderColor: COLORS.purple, borderWidth: 1 }}]
      }},
      options: {{ responsive: true, plugins: {{ legend: {{ display: false }} }} }}
    }});

    // 4. Importance Distribution
    new Chart(document.getElementById('chart-importance'), {{
      type: 'doughnut',
      data: {{
        labels: {dist_labels},
        datasets: [{{ data: {dist_values}, backgroundColor: ['#64748b','#7b8fff','#4ade80','#fb923c','#f472b6'], borderWidth: 0 }}]
      }},
      options: {{ responsive: true, plugins: {{ legend: {{ position: 'right' }} }} }}
    }});

    // 5. Source Uptime Rate
    new Chart(document.getElementById('chart-sources'), {{
      type: 'bar',
      data: {{
        labels: {source_names_json},
        datasets: [{{
          label: 'Uptime %',
          data: {source_rates_json},
          backgroundColor: {source_rates_json}.map(v => v >= 80 ? COLORS.green : v >= 50 ? COLORS.orange : '#ef4444'),
          borderWidth: 0
        }}]
      }},
      options: {{
        indexAxis: 'y',
        responsive: true,
        scales: {{ x: {{ min: 0, max: 100 }} }},
        plugins: {{ legend: {{ display: false }} }}
      }}
    }});

    // 6. Popular Tags
    new Chart(document.getElementById('chart-tags'), {{
      type: 'bar',
      data: {{
        labels: {tag_names_json},
        datasets: [{{ label: 'Count', data: {tag_values_json}, backgroundColor: COLORS.accentDim, borderColor: COLORS.accent, borderWidth: 1 }}]
      }},
      options: {{
        indexAxis: 'y',
        responsive: true,
        plugins: {{ legend: {{ display: false }} }}
      }}
    }});
  }})();
  </script>"""

    (dash_dir / "index.html").write_text(
        page_shell("Dashboard - " + SITE_TITLE, body_html, root_rel=".."),
        encoding="utf-8",
    )
    print(f"[info] built dashboard: {len(sorted_dates)} days of metrics, {len(all_sources)} sources")


# ---------------------------------------------------------------------------
# サイトマップ生成
# ---------------------------------------------------------------------------

def build_sitemap() -> None:
    """_site/ 内の全 HTML ファイルを走査して sitemap.xml を生成する。"""
    if not SITE_BASE_URL:
        print("[warn] site_base_url が未設定のため sitemap.xml をスキップします")
        return

    urls: list[dict] = []

    for html_file in sorted(SITE_DIR.rglob("*.html")):
        rel = html_file.relative_to(SITE_DIR)
        parts = rel.parts

        # URL パスを組み立て（index.html はディレクトリURLに）
        if rel.name == "index.html":
            if len(parts) == 1:
                url_path = "/"
            else:
                url_path = "/" + "/".join(parts[:-1]) + "/"
        else:
            url_path = "/" + str(rel).replace("\\", "/")

        loc = SITE_BASE_URL + url_path

        # lastmod: ファイルの更新日時
        mtime = datetime.fromtimestamp(html_file.stat().st_mtime, tz=timezone.utc)
        lastmod = mtime.strftime("%Y-%m-%d")

        # ページ種別に応じた changefreq と priority
        if url_path == "/":
            changefreq, priority = "daily", "1.0"
        elif parts[0] == "news":
            changefreq, priority = "never", "0.8"
        elif parts[0] == "month":
            changefreq, priority = "monthly", "0.6"
        elif parts[0] == "claude":
            changefreq, priority = "weekly", "0.7"
        elif parts[0] == "models":
            changefreq, priority = "weekly", "0.7"
        elif parts[0] == "tags":
            changefreq, priority = "weekly", "0.5"
        elif parts[0] == "favorites":
            changefreq, priority = "weekly", "0.5"
        elif parts[0] == "search":
            changefreq, priority = "monthly", "0.3"
        elif parts[0] == "page":
            changefreq, priority = "daily", "0.6"
        else:
            changefreq, priority = "weekly", "0.5"

        urls.append({
            "loc": loc,
            "lastmod": lastmod,
            "changefreq": changefreq,
            "priority": priority,
        })

    # XML 生成
    xml_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for u in urls:
        xml_lines.append("  <url>")
        xml_lines.append(f"    <loc>{u['loc']}</loc>")
        xml_lines.append(f"    <lastmod>{u['lastmod']}</lastmod>")
        xml_lines.append(f"    <changefreq>{u['changefreq']}</changefreq>")
        xml_lines.append(f"    <priority>{u['priority']}</priority>")
        xml_lines.append("  </url>")
    xml_lines.append("</urlset>")
    xml_lines.append("")

    sitemap_path = SITE_DIR / "sitemap.xml"
    sitemap_path.write_text("\n".join(xml_lines), encoding="utf-8")
    print(f"[info] built sitemap: {len(urls)} URLs → {sitemap_path}")


# ---------------------------------------------------------------------------
# 週報ページ
# ---------------------------------------------------------------------------

WEEKLY_MD_DIR = NEWS_DIR / "weekly"


def _render_weekly_md_to_html(md_path: Path, back_href: str, root_rel: str, history_links_html: str = "") -> str:
    """週報 Markdown を HTML ページ文字列に変換する。"""
    raw = md_path.read_text(encoding="utf-8")
    meta, body = strip_front_matter(raw)
    title = article_title_from_body(body, md_path.stem)

    article_html = _md_to_html(body)

    body_html = f"""
  <div class="layout">
    <main class="content-area">
      <div class="article-detail">
        <a class="back-link" href="{back_href}">← Back to list</a>
        <div class="article-detail-header">
          <h1 class="article-detail-title">{html.escape(title)}</h1>
          <div class="article-detail-meta">
            {html.escape(meta.get('week_start', ''))} 〜 {html.escape(meta.get('week_end', ''))}
          </div>
        </div>
        <div class="article-body">
          {article_html}
        </div>
        {history_links_html}
      </div>
    </main>
  </div>"""

    return page_shell(title, body_html, root_rel=root_rel)


def build_weekly_pages() -> None:
    """news/weekly/*.md を HTML 化する（最新を weekly/index.html、過去週を weekly/{週}/index.html に）。"""
    weekly_files = sorted(WEEKLY_MD_DIR.glob("*.md"), reverse=True) if WEEKLY_MD_DIR.exists() else []
    if not weekly_files:
        print("[info] news/weekly/ が空のため weekly ページをスキップします")
        return

    out_dir = SITE_DIR / "weekly"
    out_dir.mkdir(parents=True, exist_ok=True)

    # 過去週リンク一覧（最新ページの下部に表示）
    history_links_html = ""
    if len(weekly_files) > 1:
        links = "".join(
            f'<a href="{html.escape(f.stem)}/index.html" class="tag">{html.escape(f.stem)}</a>'
            for f in weekly_files[1:]
        )
        history_links_html = f"""
        <div class="article-detail-header" style="margin-top:24px">
          <div class="article-detail-meta">過去の週報</div>
          <div class="tag-row" style="margin-top:8px">{links}</div>
        </div>"""

    # 最新週報 → weekly/index.html
    latest = weekly_files[0]
    (out_dir / "index.html").write_text(
        _render_weekly_md_to_html(latest, back_href="../index.html", root_rel="..",
                                  history_links_html=history_links_html),
        encoding="utf-8",
    )

    # 過去週報 → weekly/{週}/index.html
    for f in weekly_files[1:]:
        week_dir = out_dir / f.stem
        week_dir.mkdir(parents=True, exist_ok=True)
        (week_dir / "index.html").write_text(
            _render_weekly_md_to_html(f, back_href="../index.html", root_rel="../.."),
            encoding="utf-8",
        )

    print(f"[info] built weekly pages: {len(weekly_files)} report(s)")


# ---------------------------------------------------------------------------
# トピック追跡ページ
# ---------------------------------------------------------------------------

TOPIC_MIN_ENTRIES = 2  # この件数以上の記事を持つ topic_id のみページ化


def _collect_topic_entries(files: list[Path]) -> dict[str, list[dict]]:
    """全日報から topic_id 付き記事を抽出し、topic_id → 記事リスト（日付降順）で返す。"""
    topics: dict[str, list[dict]] = {}

    for f in files:
        date = f.stem  # YYYY-MM-DD
        raw = f.read_text(encoding="utf-8")
        _, body = strip_front_matter(raw)

        current: dict | None = None
        seen_links: set[str] = set()

        for line in body.splitlines():
            m = re.match(r"^### \d+\. (.+)$", line)
            if m:
                current = {"date": date, "title": m.group(1).strip()}
                continue
            if current is None:
                continue
            if line.startswith("- Source: "):
                current["source"] = line[len("- Source: "):].strip()
            elif line.startswith("- Link: "):
                lm = re.search(r"\((https?://[^)]+)\)", line)
                current["link"] = lm.group(1) if lm else ""
            elif line.startswith("- Summary: "):
                current["summary"] = line[len("- Summary: "):].strip()
            elif line.startswith("- Topic: "):
                topic_id = line[len("- Topic: "):].strip()
                link = current.get("link", "")
                # 注目3件とリージョン別で同一記事が重複するため link で排除
                if topic_id and link and link not in seen_links:
                    seen_links.add(link)
                    topics.setdefault(topic_id, []).append(dict(current))

    for entries in topics.values():
        entries.sort(key=lambda x: x["date"], reverse=True)

    return topics


def build_topic_pages(files: list[Path]) -> set[str]:
    """topic_id 別のタイムラインページと一覧ページを生成し、ページ化した topic_id の集合を返す。"""
    all_topics = _collect_topic_entries(files)
    tracked = {
        tid: entries for tid, entries in all_topics.items()
        if len(entries) >= TOPIC_MIN_ENTRIES
    }

    out_dir = SITE_DIR / "topics"
    out_dir.mkdir(parents=True, exist_ok=True)

    # 個別トピックページ（タイムライン形式）
    for tid, entries in tracked.items():
        rows = []
        for e in entries:
            y, mo, _ = e["date"].split("-")
            rows.append(f"""
        <div class="article-detail-header" style="margin-top:16px">
          <div class="article-detail-meta">
            {html.escape(e['date'])} / {html.escape(e.get('source', ''))} /
            <a href="../../news/{y}/{mo}/{e['date']}/index.html">日報を見る</a>
          </div>
          <h2 style="margin:4px 0"><a href="{html.escape(_safe_url(e.get('link', '#')))}">{html.escape(e['title'])}</a></h2>
          <p>{html.escape(e.get('summary', ''))}</p>
        </div>""")

        date_range = f"{entries[-1]['date']} 〜 {entries[0]['date']}"
        body_html = f"""
  <div class="layout">
    <main class="content-area">
      <div class="article-detail">
        <a class="back-link" href="../index.html">← Back to topics</a>
        <div class="article-detail-header">
          <h1 class="article-detail-title">{html.escape(tid)}</h1>
          <div class="article-detail-meta">{len(entries)}件の報道 / {html.escape(date_range)}</div>
        </div>
        {''.join(rows)}
      </div>
    </main>
  </div>"""

        tid_dir = out_dir / _sanitize_dirname(tid)
        tid_dir.mkdir(parents=True, exist_ok=True)
        (tid_dir / "index.html").write_text(
            page_shell(f"Topic: {tid}", body_html, root_rel="../.."),
            encoding="utf-8",
        )

    # 一覧ページ（最新報道日 → 件数の順）
    sorted_topics = sorted(
        tracked.items(),
        key=lambda kv: (kv[1][0]["date"], len(kv[1])),
        reverse=True,
    )
    items = []
    for tid, entries in sorted_topics:
        items.append(f"""
        <div class="article-detail-header" style="margin-top:12px">
          <h2 style="margin:0"><a href="{html.escape(_sanitize_dirname(tid))}/index.html">{html.escape(tid)}</a></h2>
          <div class="article-detail-meta">
            {len(entries)}件 / {html.escape(entries[-1]['date'])} 〜 {html.escape(entries[0]['date'])} /
            最新: {html.escape(entries[0]['title'])}
          </div>
        </div>""")

    index_body = f"""
  <div class="layout">
    <main class="content-area">
      <div class="article-detail">
        <div class="article-detail-header">
          <h1 class="article-detail-title">Topics</h1>
          <div class="article-detail-meta">複数の報道があるトピックの経過を時系列で追跡（{len(tracked)}トピック）</div>
        </div>
        {''.join(items)}
      </div>
    </main>
  </div>"""

    (out_dir / "index.html").write_text(
        page_shell("Topics", index_body, root_rel=".."),
        encoding="utf-8",
    )

    print(f"[info] built topic pages: {len(tracked)} tracked topic(s) (of {len(all_topics)} total)")
    return set(tracked.keys())


# ---------------------------------------------------------------------------
# Atom フィード
# ---------------------------------------------------------------------------

FEED_MAX_ENTRIES = 20


def build_feed() -> None:
    """最新の日報から Atom フィード (_site/feed.xml) を生成する。"""
    if not SITE_BASE_URL:
        print("[warn] site_base_url が未設定のため feed.xml をスキップします")
        return

    files = read_news_files()[:FEED_MAX_ENTRIES]
    if not files:
        print("[info] 日報がないため feed.xml をスキップします")
        return

    entries = []
    feed_updated = ""
    for f in files:
        year, month, name = f.relative_to(NEWS_DIR).parts
        day = name.replace(".md", "")
        raw = f.read_text(encoding="utf-8")
        meta, body = strip_front_matter(raw)
        title = article_title_from_body(body, day)
        url = f"{SITE_BASE_URL}/news/{year}/{month}/{day}/"
        # 日次実行スケジュール（UTC 16:05 = JST 01:05）に合わせた近似タイムスタンプ
        updated = f"{meta.get('date', day)}T16:05:00Z"
        if not feed_updated:
            feed_updated = updated  # files は新しい順なので先頭が最新
        summary = " / ".join(extract_summary_bullets(body, max_lines=5))

        entries.append(
            "  <entry>\n"
            f"    <title>{html.escape(title)}</title>\n"
            f'    <link href="{html.escape(url)}"/>\n'
            f"    <id>{html.escape(url)}</id>\n"
            f"    <updated>{updated}</updated>\n"
            f"    <summary>{html.escape(summary)}</summary>\n"
            "  </entry>"
        )

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        f"  <title>{html.escape(SITE_TITLE)}</title>\n"
        f'  <link href="{html.escape(SITE_BASE_URL)}/"/>\n'
        f'  <link rel="self" href="{html.escape(SITE_BASE_URL)}/feed.xml"/>\n'
        f"  <id>{html.escape(SITE_BASE_URL)}/</id>\n"
        f"  <updated>{feed_updated}</updated>\n"
        + "\n".join(entries) + "\n"
        "</feed>\n"
    )

    feed_path = SITE_DIR / "feed.xml"
    feed_path.write_text(xml, encoding="utf-8")
    print(f"[info] built feed: {len(entries)} entries → {feed_path}")


# ---------------------------------------------------------------------------
# エントリポイント
# ---------------------------------------------------------------------------

def main():
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    (SITE_DIR / "style.css").write_text(CSS, encoding="utf-8")
    (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")

    files = read_news_files()
    prev_files = read_prev_files()
    test_files = read_test_files()
    all_files = files + prev_files + test_files

    build_index_pages(files, prev_files=prev_files, test_files=test_files)
    tracked_topics = build_topic_pages(files)
    build_article_pages(all_files, linkable_topics=tracked_topics)
    build_tag_pages(all_files)
    build_search_index(all_files)
    build_search_page()
    build_model_page()
    build_claude_pages()
    build_favorites_pages()
    build_dashboard_page()
    build_weekly_pages()
    build_sitemap()
    build_feed()

    print(f"[info] built site: {SITE_DIR}")
    print(f"[info]   {len(files)} articles, {len(prev_files)} prev articles, {max(1, (len(files) + PAGE_SIZE - 1) // PAGE_SIZE)} index page(s)")


if __name__ == "__main__":
    main()
